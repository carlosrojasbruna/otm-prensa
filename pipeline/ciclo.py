"""Ciclo del pipeline OTM-Prensa: encadena los agentes sobre la máquina de estados de pipeline/orquestador.py.

El ciclo tiene dos tramos separados por la revisión humana 1 (GOB01 §2). En la máquina de estados
`simulada` solo se alcanza desde `revisada`, y `revisada` exige un `revisor` humano: el ciclo nunca
lo inventa. Por eso:

  Tramo A (automático, sin revisor):
    python -m pipeline.ciclo [--noticia N.json ...] [--con-filtro] [--max-tareas N] [--nivel P|S|U]
    explorador → filtro → diseñador (2 candidatos) → evaluador ×3 por candidato (mediana por criterio)
    → se elige el mejor candidato (el otro queda `archivada`) → iteración diseñador ↔ evaluador
    (máx. 3 evaluaciones; si no llega al umbral: `archivada` con diagnóstico).
    Cada tarea que alcanza el umbral queda en `evaluada`, pendiente de la revisión humana 1.
    Selección (solo con el explorador): el filtro corre sobre TODAS las noticias aceptadas; las que pasan se
    ordenan por puntaje del filtro (mayor primero; en empate, medio barajado por semana ISO, fecha más reciente y
    orden del explorador) y se procesan en ese orden respetando `cuota_por_medio` y `cuotas_por_area` de MED01,
    hasta juntar `--max-tareas`. Antes de ese orden, un cupo se reserva para el «área de turno»: la que tiene
    menos tareas publicadas en el catálogo y alguna noticia que pase el filtro (pipeline/config.yaml). El nivel rota S, P, U según las tareas ya logradas. Con `--noticia` no cambia
    nada: las noticias del archivo se procesan en el orden dado.

  Tramo B (lo lanza quien hizo la revisión humana 1 de ESOS expedientes):
    python -m pipeline.ciclo --continuar ID [ID ...] --revisor "Nombre Apellido"
    evaluada → revisada → simulador (6 corridas) → redactor → ilustrador → verificador
    (si rechaza: con_guia → simulada, se rehace la guía una vez; al segundo rechazo: `archivada`)
    → verificada → bibliotecario en dry-run. Se detiene en `verificada`: `publicada` exige la
    revisión humana 2 y no se simula.
    `--continuar` también reanuda expedientes que quedaron a medio camino (error o tope): retoma
    desde su estado actual; `--revisor` solo se exige si el expediente está en `evaluada`.

Otras órdenes: `--estado` lista los expedientes y su estado. `--archivar ID ... --motivo M --revisor R` archiva
desde cualquier estado no terminal, sin API: en `borrador`/`evaluada` es una revisión humana 1 negativa; más adelante
(versión intermedia reemplazada) queda la marca `archivo_humano`. `--continuar ID ... --hasta-evaluada` (sin
`--revisor`) reanuda borradores solo hasta `evaluada`, pendientes de la revisión humana 1.

Verificación previa (CP2): antes de pasar a `revisada` y antes de simular corre el verificador solo con código
sobre la tarea (cifras buscadas en toda la nota, ±1 párrafo; fuentes de recursos; invariante 3). Un hallazgo crítico
sobre la tarea —aquí o en el verificador después de la guía— deja el expediente en `evaluada` con la marca
`hallazgos_tarea`, pendiente de la revisión humana 1 (nueva versión, `--archivar` o `--continuar --revisor R
--aceptar-hallazgos`). `--version-sin-cambios ID --motivo M` rescata una tarea archivada por un falso rechazo
(v+1 idéntica, evaluación heredada, simulación y guía reutilizables; sin API). Solo un rechazo que concierne a la guía la rehace; al segundo, se archiva.

Invariantes que aplica este módulo además de las del orquestador:
  - Condición 1 de CP1: `evaluador.corridas` corridas por evaluación; puntaje oficial = mediana por
    criterio; todas las corridas en `evaluacion_corridas.json` (esquema local
    pipeline/esquemas/evaluacion_corridas.schema.json); rango del total >= `rango_inestable` →
    marca `evaluacion_inestable` en el expediente.
  - Invariante 6: antes de simular se comprueba `verificar_aislamiento(vista_estudiante(tarea), tarea)`;
    el hook del adapter (simulador/adapter/hooked.py) vuelve a comprobar cada llamada de estudiante.
  - Invariante 8: `evaluacion.reproducibilidad` se reconstruye en cada transición con modelo, versión
    de modelo (la que devuelve la API), versión de prompt y costo de cada agente que corrió para la
    tarea, más RUB01, MAR03, MED01, diseño del simulador, fecha y costo total.
  - Tope (GOB01 §3): todas las llamadas pasan por un `Contador` que envuelve al cliente de la API y
    suma el costo con pipeline.llm.costo_usd; antes de cada llamada comprueba
    gasto_semana_previo + gasto_ciclo < fraccion_detencion × tope_semanal_usd. Si se alcanza, el ciclo
    se detiene, cada expediente queda en su último estado válido y se escribe el registro del ciclo en
    pipeline/state/ciclos/ y el gasto en pipeline/state/gasto_semanal.json.

La clave de la API sale solo de pipeline/apikey.py (vía el cliente que crea el Contador).
"""
from __future__ import annotations

import argparse
import copy
import functools
import hashlib
import json
import re
import sys
import threading
import traceback
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping

RAIZ = Path(__file__).resolve().parents[1]
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from jsonschema import Draft202012Validator  # noqa: E402

from pipeline import invariantes as inv  # noqa: E402
from pipeline import orquestador as orq  # noqa: E402
from pipeline.llm import CLAVES_USO, config, costo_usd, modelo_de  # noqa: E402

DIR_STATE = RAIZ / "pipeline" / "state"
ESQUEMA_CORRIDAS = json.loads(
    (RAIZ / "pipeline" / "esquemas" / "evaluacion_corridas.schema.json").read_text(encoding="utf-8"))
NIVELES_ROTACION = ("S", "P", "U")
MAX_RECHAZOS_VERIFICADOR = 2  # 1.er rechazo: se rehace la guía; 2.º: se archiva


# =========================================================================== utilidades
def ahora_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _json(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2, default=str) + "\n"


def _ruta_marca(ruta: Any) -> str:
    """Ruta para una marca del expediente: relativa a la raíz del repo (POSIX) si está dentro, para que el
    expediente no lleve rutas absolutas de la máquina o del runner; si está fuera (tests), absoluta."""
    if not ruta:
        return ""
    p = Path(ruta).resolve()
    try:
        return p.relative_to(inv.RAIZ.resolve()).as_posix()
    except ValueError:
        return str(p)


def _ruta_de_marca(marca: str) -> Path:
    """Inversa de _ruta_marca: una ruta relativa se resuelve contra la raíz del repo."""
    p = Path(marca)
    return p if p.is_absolute() else inv.RAIZ / p


def _escribir(ruta: Path, contenido: Any) -> Path:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(contenido if isinstance(contenido, str) else _json(contenido), encoding="utf-8")
    return ruta


def semana_iso(d: date | None = None) -> str:
    a, s, _ = (d or datetime.now(timezone.utc).date()).isocalendar()
    return f"{a}-W{s:02d}"


def version_med01() -> str:
    import yaml

    rutas = sorted((RAIZ / "insumos" / "medios").glob("MED01_*.yaml"), key=inv._version_de_archivo)
    return str(yaml.safe_load(rutas[-1].read_text(encoding="utf-8"))["version"])


# MED01: BBC Mundo es el «mismo medio que `bbc`» y «cuenta como BBC a efectos de cuota por medio».
# MED01 v1.8: lo mismo para El Deportivo (La Tercera) y Cooperativa Deportes, que entran como medios aparte.
MISMO_MEDIO = {"bbcmundo": "bbc", "eldeportivo": "latercera", "cooperativadeportes": "cooperativa"}


AREAS = ("medio_ambiente", "economia", "salud", "ciencia_tecnologia", "deporte", "transporte_ciudad", "sociedad_datos")


def tareas_publicadas_por_area(catalogo: Path | None = None) -> dict[str, dict]:
    """{area: {"tareas": n, "ultima": "AAAA-MM-DD" | None}} según `tareas/catalogo.json` (solo lo publicado)."""
    ruta = catalogo if catalogo is not None else RAIZ / "tareas" / "catalogo.json"
    res = {a: {"tareas": 0, "ultima": None} for a in AREAS}
    if ruta.exists():
        for t in json.loads(ruta.read_text(encoding="utf-8")).get("tareas", []):
            d = res.setdefault(t.get("area"), {"tareas": 0, "ultima": None})
            d["tareas"] += 1
            f = str(t.get("fecha_publicacion") or "")[:10] or None
            if f and (d["ultima"] is None or f > d["ultima"]):
                d["ultima"] = f
    return res


def orden_por_deficit(publicadas: Mapping[str, Mapping]) -> list[str]:
    """Áreas de la más escasa a la más cubierta: menos tareas publicadas primero; en empate, la que lleva más
    tiempo sin publicar (una sin ninguna publicación va antes) y, al final, el orden de `AREAS`."""
    areas = [a for a in AREAS if a in publicadas] + sorted(a for a in publicadas if a not in AREAS and a)
    return sorted(areas, key=lambda a: (int(publicadas[a].get("tareas", 0)), publicadas[a].get("ultima") or "",
                                        areas.index(a)))


def reglas_seleccion() -> dict:
    """Cuotas y medios de la MED01 vigente, para elegir entre las noticias que pasan el filtro, más el «área de
    turno» de pipeline/config.yaml (`seleccion.area_de_turno`) con el conteo del catálogo publicado.
    Los medios con `activo: false` (MED01 v1.6) no entran en el orden de desempate."""
    import yaml

    rutas = sorted((RAIZ / "insumos" / "medios").glob("MED01_*.yaml"), key=inv._version_de_archivo)
    med = yaml.safe_load(rutas[-1].read_text(encoding="utf-8"))
    reglas = {"version_med01": str(med["version"]), "cuota_por_medio": med.get("cuota_por_medio"),
              "cuotas_por_area": dict(med.get("cuotas_por_area") or {}),
              "medios": [m["id"] for m in med.get("medios", []) if m.get("activo", True)]}
    turno = dict((config().get("seleccion") or {}).get("area_de_turno") or {})
    if turno.get("activo"):
        reglas["area_de_turno"] = {"intentos": int(turno.get("intentos", 2)),
                                   "publicadas": tareas_publicadas_por_area()}
    return reglas


SEMANA_BASE_BARAJADO = (2026, 40)   # primera semana del piloto: desde aquí se encadena la regla «no repetir arriba»
PUESTOS_SIN_REPETIR = 3             # = cupos de un ciclo: quien estuvo entre los 3 primeros no repite la semana siguiente


def _semana_iso(semana: str) -> tuple[int, int] | None:
    m = re.fullmatch(r"(\d{4})-W(\d{2})", str(semana))
    try:
        return (int(m.group(1)), int(m.group(2))) if m and date.fromisocalendar(int(m.group(1)), int(m.group(2)), 1) else None
    except ValueError:
        return None


def orden_de_medios(medios: Iterable[str], semana: str) -> list[str]:
    """Medios barajados para la semana ISO `semana` («2026-W51»), reproducible y sin estado guardado.
    1. Orden crudo: hash de (semana, medio). Cambia entero de una semana a otra y no depende del lugar del medio
       en MED01, así que entre dos medios cualesquiera gana uno u otro la mitad de las veces.
    2. Sin repetir arriba: los medios que quedaron entre los `PUESTOS_SIN_REPETIR` primeros la semana anterior
       pasan al final esta semana (en su orden crudo). La regla se encadena desde `SEMANA_BASE_BARAJADO`.
    Con una semana que no es «AAAA-Www», o anterior a la base, vale solo el orden crudo."""
    unicos = sorted(dict.fromkeys(medios))

    def crudo(etiqueta: str) -> list[str]:
        return sorted(unicos, key=lambda m: hashlib.sha256(f"otm-prensa|{etiqueta}|{m}".encode("utf-8")).hexdigest())

    iso = _semana_iso(semana)
    k = min(PUESTOS_SIN_REPETIR, len(unicos) // 2)
    if iso is None or iso < SEMANA_BASE_BARAJADO or k < 1:
        return crudo(str(semana))
    lunes = date.fromisocalendar(*SEMANA_BASE_BARAJADO, 1)
    fin = date.fromisocalendar(*iso, 1)
    orden = crudo("%d-W%02d" % SEMANA_BASE_BARAJADO)
    while lunes < fin:
        lunes = date.fromordinal(lunes.toordinal() + 7)
        y, w, _ = lunes.isocalendar()
        arriba = set(orden[:k])
        base = crudo(f"{y}-W{w:02d}")
        orden = [m for m in base if m not in arriba] + [m for m in base if m in arriba]
    return orden


def orden_de_seleccion(noticias: list[dict], medios: list[str], semana: str) -> list[dict]:
    """Noticias ya filtradas, en el orden en que el ciclo las procesa: puntaje del filtro (mayor primero); en
    empate, el medio según `orden_de_medios` (barajado por semana), luego la fecha más reciente y, al final,
    el orden en que las entregó el explorador."""
    barajados = orden_de_medios(medios, str(semana))
    n_medios = max(len(barajados), 1)

    def clave(par):
        i, n = par
        try:
            pos = barajados.index(n.get("medio_id"))
        except ValueError:          # medio fuera de MED01: al final de los empates
            pos = n_medios
        try:
            dia = date.fromisoformat(str(n.get("fecha", ""))[:10]).toordinal()
        except ValueError:
            dia = 0
        return (-int(n["filtro"]["total"]), pos, -dia, i)
    return [n for _, n in sorted(enumerate(noticias), key=clave)]


class TopeAlcanzado(Exception):
    """Gasto de la semana >= fraccion_detencion × tope_semanal_usd. No hereda de RuntimeError a
    propósito: los agentes reintentan ante RuntimeError y esto no debe reintentarse."""


class ErrorEtapa(Exception):
    """Una etapa no produjo un resultado utilizable; el expediente queda en su estado."""


# =========================================================================== contador de gasto
class Contador:
    """Cliente de la API que envuelve al real (o a un ClienteFalso) y lleva la cuenta del gasto.

    Tiene la misma interfaz que usan pipeline.llm.llamar y el evaluador (`.messages.create`).
    Antes de cada llamada comprueba el límite; después suma el costo con pipeline.llm.costo_usd."""

    def __init__(self, real=None, *, limite_usd: float, previo_usd: float = 0.0):
        self._real = real
        self.limite_usd = float(limite_usd)
        self.previo_usd = float(previo_usd)
        self.total = 0.0
        self.registro: list[dict] = []  # una entrada por llamada: modelo pedido, modelo respuesta, usd
        self.alcanzado = False
        self._lock = threading.Lock()
        self.messages = self

    # --- cliente
    def _cliente(self):
        if self._real is None:
            import anthropic

            from pipeline.apikey import api_key
            self._real = anthropic.Anthropic(api_key=api_key())
        return self._real

    def verificar(self) -> None:
        with self._lock:
            if self.previo_usd + self.total >= self.limite_usd:
                self.alcanzado = True
                raise TopeAlcanzado(
                    f"gasto semanal {self.previo_usd + self.total:.4f} USD >= límite {self.limite_usd:.4f} USD "
                    f"(fraccion_detencion × tope_semanal_usd)")

    def create(self, **kwargs):
        self.verificar()
        r = self._cliente().messages.create(**kwargs)
        uso = {k: getattr(getattr(r, "usage", None), k, 0) or 0 for k in CLAVES_USO}
        usd = costo_usd(uso, kwargs["model"])
        with self._lock:
            self.total = round(self.total + usd, 6)
            self.registro.append({"modelo": kwargs["model"], "modelo_respuesta": getattr(r, "model", kwargs["model"]),
                                  "usd": usd})
        return r

    def sumar_externo(self, usd: float, modelo: str = "externo") -> None:
        """Gasto que no pasó por este cliente (p. ej. backend `claude_p` del simulador)."""
        with self._lock:
            self.total = round(self.total + (usd or 0.0), 6)
            self.registro.append({"modelo": modelo, "modelo_respuesta": modelo, "usd": usd or 0.0})

    # --- medición por tramo
    def marca(self) -> int:
        with self._lock:
            return len(self.registro)

    def desde(self, marca: int) -> list[dict]:
        with self._lock:
            return list(self.registro[marca:])

    @property
    def gastado_semana(self) -> float:
        return round(self.previo_usd + self.total, 6)

    def restante(self) -> float:
        return max(0.0, round(self.limite_usd - self.gastado_semana, 6))


# =========================================================================== agentes (inyectables)
def _explorar_real(*, cliente, tope_usd: float) -> dict:
    from pipeline.agentes.explorador.run import explorar
    return explorar(cliente=cliente, tope_usd=tope_usd)


def _filtrar_real(noticia: dict, *, cliente) -> dict:
    from pipeline.agentes.filtro.run import filtrar
    return filtrar(noticia, cliente=cliente)


def _disenar_real(noticia: dict, nivel: str, *, cliente, texto_noticia: str | None) -> dict:
    from pipeline.agentes.disenador.run import disenar
    return disenar(noticia, nivel, cliente=cliente, texto_noticia=texto_noticia)


def _iterar_real(tarea: dict, evaluacion: dict, noticia: dict, *, cliente, texto_noticia: str | None) -> dict:
    from pipeline.agentes.disenador.run import iterar
    return iterar(tarea, evaluacion, noticia, cliente=cliente, texto_noticia=texto_noticia)


def _evaluar_real(entrada: dict, *, cliente) -> dict:
    from pipeline.agentes.evaluador.evaluador import evaluar
    return evaluar(entrada, cliente=cliente)


def _simular_real(tarea: dict, dir_tarea: Path, *, cliente, presupuesto_usd: float) -> dict:
    """Adapter SIM01 (simulador/adapter/lanzador.py). Devuelve trazas, errores, manifiesto y la
    carpeta de transcripciones (sim/corridas/*.md)."""
    from simulador.adapter import _comun, lanzador

    backend = _comun.config_sim()["backend"]
    res = lanzador.lanzar(tarea, dir_tarea, backend=backend, cliente=cliente, presupuesto_usd=presupuesto_usd)
    ruta_m = Path(dir_tarea) / "sim" / "manifiesto.json"
    res["manifiesto"] = json.loads(ruta_m.read_text(encoding="utf-8")) if ruta_m.exists() else {}
    res["dir_transcripciones"] = str(res["dir_corridas"])
    res["costo_externo_usd"] = res["costo_usd"] if backend != "api" else 0.0
    return res


def _redactar_real(tarea, trazas, transcripciones, contexto, *, cliente, texto_noticia) -> dict:
    from pipeline.agentes.redactor.run import redactar
    return redactar(tarea, trazas, transcripciones, contexto, cliente=cliente, texto_noticia=texto_noticia)


def _ilustrar_real(tarea: dict, *, cliente) -> dict:
    from pipeline.agentes.ilustrador.run import ilustrar
    return ilustrar(tarea, cliente=cliente)


def _verificar_real(tarea, guia, trazas, noticia, *, cliente, texto_noticia) -> dict:
    from pipeline.agentes.verificador.run import verificar
    return verificar(tarea, guia, trazas, noticia=noticia, texto_noticia=texto_noticia, cliente=cliente)


def _verificar_tarea_real(tarea, noticia, *, texto_noticia) -> dict:
    from pipeline.agentes.verificador.run import verificar_tarea
    return verificar_tarea(tarea, noticia, texto_noticia=texto_noticia)


def _publicar_dry_run(tarea, guia, evaluacion, trazas, *, texto_noticia) -> dict:
    """Bibliotecario en ensayo: valida y calcula, no escribe ni ejecuta nada."""
    from pipeline.agentes.bibliotecario.run import publicar
    lineas: list[str] = []
    plan = publicar(tarea, guia, evaluacion, trazas=trazas, texto_noticia=texto_noticia,
                    ejecutar_real=False, salida=lineas.append)
    return {"ruta": plan.ruta, "rama": plan.rama, "lineas": lineas}


def cargar_transcripciones(directorio: str | Path) -> dict[str, str]:
    return {p.stem: p.read_text(encoding="utf-8") for p in sorted(Path(directorio).glob("*.md"))}


def _versiones_prompt() -> dict[str, str]:
    """Versión de prompt de cada agente, leída de su módulo o config (sin red)."""
    from pipeline.agentes.disenador import run as dis
    from pipeline.agentes.evaluador import evaluador as ev
    from pipeline.agentes.filtro import run as fil
    from pipeline.agentes.ilustrador import run as ilu
    from pipeline.agentes.redactor import run as red
    from pipeline.agentes.verificador import run as ver
    v = {"filtro": fil.VERSION_PROMPT, "disenador": dis.VERSION_PROMPT, "evaluador": ev.VERSION_PROMPT,
         "redactor": red.VERSION_PROMPT, "redactor_escenarios": red.VERSION_PROMPT,
         "ilustrador": str(ilu.CFG["version_prompt"]), "verificador": str(ver.CONFIG["version_prompt"])}
    try:  # el explorador lo actualiza otro agente en paralelo: no se exige su forma
        from pipeline.agentes.explorador import run as exp_mod
        v["explorador"] = str(exp_mod.VERSION_PROMPT)
    except Exception:  # noqa: BLE001
        v["explorador"] = "desconocida"
    return v


@dataclass
class Agentes:
    """Funciones de cada agente. Los tests sustituyen las que quieran (sin red)."""
    explorar: Callable = _explorar_real
    filtrar: Callable = _filtrar_real
    disenar: Callable = _disenar_real
    iterar: Callable = _iterar_real
    evaluar: Callable = _evaluar_real
    simular: Callable = _simular_real
    redactar: Callable = _redactar_real
    ilustrar: Callable = _ilustrar_real
    verificar: Callable = _verificar_real
    verificar_tarea: Callable = _verificar_tarea_real   # solo código, sin modelo: antes de simular (CP2)
    publicar: Callable = _publicar_dry_run
    versiones_prompt: Callable = _versiones_prompt


# =========================================================================== evaluación (condición 1 de CP1)
def entrada_evaluador(tarea: Mapping[str, Any]) -> dict:
    """Tarea del contrato → entrada del evaluador (forma de evaluador.construir_mensaje).

    Mismas condiciones que en la calibración (CP1): nivel declarado, título, tipo de texto, texto que
    recibe el estudiante y recursos declarados. No se entrega `task_space` ni el mapa a priori del
    ciclo (las tareas-oro se calibraron sin él; el evaluador juzga la tarea, no lo que el diseñador
    dice de ella)."""
    est = tarea["estudiante"]
    nivel = {"nivel": tarea["nivel_principal"]}
    if tarea.get("sub_tramo"):
        nivel["sub_tramo"] = tarea["sub_tramo"]
    texto = est["enunciado_es"].strip()
    if est.get("foto_descripcion", "").strip():
        texto += "\n\n[Imagen que acompaña la tarea] " + est["foto_descripcion"].strip()
    recursos = [f"{r['id']} ({r['que_es']}), disponible a solicitud del grupo: {r['contenido']}"
                for r in est.get("recursos_a_solicitud", [])]
    recursos += [f"{r['id']} ({r['que_es']}), entregado de entrada (ya escrito en el enunciado): {r['contenido']}"
                 for r in tarea.get("recursos_de_entrada", [])]
    return {"titulo": tarea["titulo"], "nivel_declarado": nivel, "forma_texto": "enunciado para estudiantes",
            "texto": texto, "recursos": recursos, "mapa_ciclo": None}


def mediana_rub01(rubs: list[Mapping[str, Any]]) -> tuple[dict, dict]:
    """Puntaje oficial = mediana por criterio (con n par, la mediana inferior: lectura conservadora).
    Justificación, cita y mejora se toman de la primera corrida cuyo puntaje es la mediana.
    Devuelve (rub01, detalle {por_criterio, corrida_fuente, total, regla})."""
    if not rubs:
        raise ValueError("no hay corridas del evaluador")
    ids = list(rubs[0]["criterios"])
    criterios, fuente, por_criterio, mejoras = {}, {}, {}, []
    for cid in ids:
        pts = sorted(int(r["criterios"][cid]["puntaje"]) for r in rubs)
        med = pts[(len(pts) - 1) // 2]
        k = next(i for i, r in enumerate(rubs) if int(r["criterios"][cid]["puntaje"]) == med)
        criterios[cid] = copy.deepcopy(dict(rubs[k]["criterios"][cid]))
        fuente[cid], por_criterio[cid] = k + 1, med
        if med < 2:
            m = next((m for m in rubs[k].get("mejoras", []) if m["criterio"] == cid), None)
            if m is None:
                raise ValueError(f"la corrida {k + 1} puntúa {cid}={med} sin mejora")
            mejoras.append(copy.deepcopy(dict(m)))
    total = sum(por_criterio.values())
    rub = {"version_rubrica": rubs[0]["version_rubrica"], "criterios": criterios, "total": total, "mejoras": mejoras}
    detalle = {"regla": "mediana por criterio (n par: mediana inferior)", "total": total,
               "por_criterio": por_criterio, "corrida_fuente": fuente}
    return rub, detalle


def validar_corridas(doc: Mapping[str, Any]) -> list[str]:
    errores = [f"evaluacion_corridas: {'/'.join(map(str, e.absolute_path)) or '(raíz)'}: {e.message}"
               for e in Draft202012Validator(ESQUEMA_CORRIDAS).iter_errors(doc)]
    for ev in doc.get("evaluaciones", []):
        for c in ev.get("corridas", []):
            errores += list(inv.validar_contra_esquema(c.get("rub01"), "evaluacion_rub01").errores)
    return errores


# =========================================================================== rutas
@dataclass
class Rutas:
    expedientes: Path = DIR_STATE / "expedientes"
    trabajo: Path = DIR_STATE / "trabajo"
    ciclos: Path = DIR_STATE / "ciclos"
    gasto_semanal: Path = DIR_STATE / "gasto_semanal.json"

    def de(self, tarea_id: str) -> Path:
        return self.trabajo / tarea_id


def gasto_semana(ruta: Path, semana: str) -> float:
    if not ruta.exists():
        return 0.0
    return float(json.loads(ruta.read_text(encoding="utf-8")).get("semanas", {}).get(semana, {}).get("usd", 0.0))


def registrar_gasto_semana(ruta: Path, semana: str, ciclo_id: str, usd: float) -> None:
    datos = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {
        "descripcion": "Gasto en la API por semana ISO (lo escribe pipeline/ciclo.py; GOB01 §3).", "semanas": {}}
    s = datos["semanas"].setdefault(semana, {"usd": 0.0, "ciclos": []})
    s["usd"] = round(s["usd"] + usd, 6)
    s["ciclos"].append({"ciclo_id": ciclo_id, "usd": round(usd, 6)})
    _escribir(ruta, datos)


# =========================================================================== ciclo
def _con_cierre_de_emergencia(orden: Callable) -> Callable:
    """Si una orden del ciclo termina con una excepción no capturada (o se interrumpe), el gasto ya hecho
    se persiste igual en gasto_semanal.json y el registro del ciclo se escribe con el error. Sin esto, el
    tope semanal subestimaría el gasto. La excepción original se vuelve a lanzar."""
    @functools.wraps(orden)
    def envuelta(self, *a, **kw):
        try:
            return orden(self, *a, **kw)
        except BaseException as err:
            self._cierre_de_emergencia(err)
            raise
    return envuelta


@dataclass
class Ciclo:
    agentes: Agentes = field(default_factory=Agentes)
    rutas: Rutas = field(default_factory=Rutas)
    cliente: Any = None                 # cliente real o falso; None = anthropic con pipeline/apikey.py
    tope_semanal_usd: float | None = None
    fraccion_detencion: float | None = None
    presupuesto_ciclo_usd: float | None = None  # tope adicional solo para este ciclo (p. ej. el prototipo)
    corridas_evaluador: int | None = None
    rango_inestable: int | None = None
    corridas_simulador: int | None = None
    salida: Callable[[str], None] = print
    # Invariante 3: si el texto de la noticia no vino por --texto-noticia, se relee del enlace original
    # (solo en memoria, respetando robots.txt). La CLI lo activa; los tests no tocan la red.
    releer_noticia: bool = False
    leer_noticia: Callable[[str], str] | None = None
    # Reglas de selección entre noticias filtradas (cuotas y orden de medios). None = MED01 vigente.
    seleccion: dict | None = None

    def __post_init__(self):
        cfg = config()
        self.tope_semanal_usd = float(self.tope_semanal_usd if self.tope_semanal_usd is not None
                                      else cfg["tope_semanal_usd"])
        self.fraccion_detencion = float(self.fraccion_detencion if self.fraccion_detencion is not None
                                        else cfg["fraccion_detencion"])
        self.corridas_evaluador = int(self.corridas_evaluador or cfg["evaluador"]["corridas"])
        self.rango_inestable = int(self.rango_inestable or cfg["evaluador"]["rango_inestable"])
        self.corridas_simulador = int(self.corridas_simulador or cfg["simulador"]["corridas_por_tarea"])
        self.semana = semana_iso()
        self.ciclo_id = "ciclo_" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        previo = gasto_semana(self.rutas.gasto_semanal, self.semana)
        limite = self.fraccion_detencion * self.tope_semanal_usd
        if self.presupuesto_ciclo_usd is not None:
            limite = min(limite, previo + float(self.presupuesto_ciclo_usd))
        self.contador = Contador(self.cliente, limite_usd=limite, previo_usd=previo)
        self.registro: dict[str, Any] = {
            "ciclo_id": self.ciclo_id, "inicio": ahora_utc(), "fin": None, "semana": self.semana,
            "parametros": {"tope_semanal_usd": self.tope_semanal_usd, "fraccion_detencion": self.fraccion_detencion,
                           "presupuesto_ciclo_usd": self.presupuesto_ciclo_usd, "limite_usd": round(limite, 6),
                           "gasto_semana_previo_usd": previo, "corridas_evaluador": self.corridas_evaluador,
                           "rango_inestable": self.rango_inestable, "corridas_simulador": self.corridas_simulador},
            "detenido_por_tope": False, "eventos": [], "expedientes": {}, "noticias": [],
            "pendientes_humanos": [], "errores": [],
        }
        self._versiones: dict[str, str] | None = None
        self._textos: dict[str, str] = {}

    # ------------------------------------------------------------------ registro
    def evento(self, tipo: str, **datos) -> None:
        self.registro["eventos"].append({"fecha": ahora_utc(), "tipo": tipo, **datos})

    def versiones(self) -> dict[str, str]:
        if self._versiones is None:
            self._versiones = self.agentes.versiones_prompt()
        return self._versiones

    def _guardar(self, exp: orq.Expediente) -> orq.Expediente:
        orq.guardar(exp, self.rutas.expedientes)
        self.registro["expedientes"][exp.tarea_id] = exp.estado
        d = self.rutas.de(exp.tarea_id)
        art = exp.artefactos
        _escribir(d / "tarea.json", art["tarea"])
        for nombre in ("evaluacion", "guia"):
            if nombre in art:
                _escribir(d / f"{nombre}.json", art[nombre])
            elif (d / f"{nombre}.json").exists():
                (d / f"{nombre}.json").unlink()  # descartado por un retroceso
        if "trazas_resumen" in art:
            _escribir(d / "trazas_resumen.json", art["trazas_resumen"])
        return exp

    def _texto(self, clave: str, url: str | None) -> str | None:
        """Texto de la noticia en memoria (invariante 3). Nunca se escribe a disco."""
        if clave in self._textos or not (self.releer_noticia and url):
            return self._textos.get(clave)
        leer = self.leer_noticia
        if leer is None:
            from pipeline.agentes.explorador.run import bajar_cuerpo as leer
        try:
            self._textos[clave] = leer(url)
        except Exception as err:  # noqa: BLE001 — sin texto la invariante 3 no se puede comprobar: se registra
            self._textos[clave] = None
            self.evento("invariante3_sin_texto", clave=clave, error=str(err)[:200])
        return self._textos[clave]

    def _texto_de(self, exp: orq.Expediente) -> str | None:
        n = exp.artefactos.get("noticia") or exp.artefactos["tarea"].get("noticia") or {}
        return self._texto(exp.tarea_id, n.get("url"))

    def _transicionar(self, exp: orq.Expediente, destino: str, **kw) -> orq.Expediente:
        texto = self._texto_de(exp)
        nuevo = orq.transicionar(exp, destino, texto_noticia=texto, **kw)
        nuevo.marcas.pop("ultimo_error", None)
        self.evento("transicion", tarea_id=exp.tarea_id, de=exp.estado, a=destino,
                    **({"motivo": kw["motivo"]} if kw.get("motivo") else {}))
        return self._guardar(nuevo)

    def _archivar(self, exp: orq.Expediente, motivo: str) -> orq.Expediente:
        return self._transicionar(exp, "archivada", motivo=motivo)

    # ------------------------------------------------------------------ gasto por agente
    def _medir(self, agente: str, fn: Callable, *a, exps: Iterable[orq.Expediente] = (), **kw):
        """Corre `fn` y atribuye su gasto (llamadas del Contador en ese tramo) a `agente` en cada
        expediente de `exps`. Devuelve (resultado, llamadas)."""
        self.contador.verificar()
        m = self.contador.marca()
        exps = list(exps)
        try:
            res = fn(*a, **kw)
        finally:
            llamadas = self.contador.desde(m)
            usd = round(sum(x["usd"] for x in llamadas), 6)
            self.evento("agente", agente=agente, tareas=[e.tarea_id for e in exps], llamadas=len(llamadas), usd=usd)
            for e in exps:
                self._anotar_agente(e, agente, llamadas)
        if self.contador.alcanzado:  # un agente pudo atrapar TopeAlcanzado (p. ej. el lanzador por corrida)
            raise TopeAlcanzado("tope alcanzado durante " + agente)
        return res, llamadas

    def _clave_agente(self, agente: str, modelo: str) -> str:
        """Agentes con dos modelos se registran por separado (invariante 8: modelo de cada agente)."""
        try:
            if agente == "simulador" and modelo == modelo_de("simulador_codificador") != modelo_de("simulador"):
                return "simulador_codificador"
            if agente == "redactor" and modelo == modelo_de("redactor_escenarios") != modelo_de("redactor"):
                return "redactor_escenarios"
        except KeyError:
            pass
        return agente

    def _anotar_agente(self, exp: orq.Expediente, agente: str, llamadas: list[dict]) -> None:
        reg = exp.marcas.setdefault("agentes", {})
        for ll in llamadas:
            clave = self._clave_agente(agente, ll["modelo"])
            e = reg.setdefault(clave, {"modelo": ll["modelo"], "versiones_modelo": [], "costo_usd": 0.0, "llamadas": 0})
            if ll["modelo_respuesta"] not in e["versiones_modelo"]:
                e["versiones_modelo"].append(ll["modelo_respuesta"])
            e["costo_usd"] = round(e["costo_usd"] + ll["usd"], 6)
            e["llamadas"] += 1

    def _anotar_compartido(self, exps: Iterable[orq.Expediente], agente: str, llamadas: list[dict]) -> None:
        for e in exps:
            self._anotar_agente(e, agente, llamadas)
            e.marcas.setdefault("costos_compartidos", [])
            if agente not in e.marcas["costos_compartidos"]:
                e.marcas["costos_compartidos"].append(agente)

    # ------------------------------------------------------------------ invariante 8
    def reproducibilidad(self, exp: orq.Expediente) -> dict:
        vers = self.versiones()
        agentes = {}
        for nombre, e in sorted(exp.marcas.get("agentes", {}).items()):
            ent = {"modelo": e["modelo"], "version_modelo": ",".join(e["versiones_modelo"]) or e["modelo"],
                   "costo_usd": round(e["costo_usd"], 6)}
            if nombre in vers:
                ent["version_prompt"] = vers[nombre]
            elif nombre == "simulador_codificador" or nombre == "simulador":
                ins = (exp.marcas.get("simulador_manifiesto") or {}).get("insumos_simulador", {})
                ent["version_prompt"] = ins.get("INS09") or "INS09"
            agentes[nombre] = ent
        trazas = exp.artefactos.get("trazas_resumen")
        return {
            "agentes": agentes,
            "version_prompt": {k: v["version_prompt"] for k, v in agentes.items() if "version_prompt" in v},
            "version_rubrica": exp.artefactos.get("evaluacion", {}).get("rub01", {}).get("version_rubrica")
            or inv.cargar_rub01()["version"],
            "version_MAR03": exp.marcas.get("version_MAR03", "1.0"),
            "version_MED01": version_med01(),
            "diseno_simulador": trazas["diseno"] if trazas else None,
            "fecha": ahora_utc(),
            "costo_usd": round(sum(v["costo_usd"] for v in agentes.values()), 6),
        }

    def _evaluacion_actualizada(self, exp: orq.Expediente, trazas: dict | None = None) -> dict:
        ev = copy.deepcopy(exp.artefactos["evaluacion"])
        tmp = orq.Expediente.desde_dict(exp.a_dict())
        if trazas is not None:
            tmp.artefactos["trazas_resumen"] = trazas
        ev["reproducibilidad"] = self.reproducibilidad(tmp)
        return ev

    # ------------------------------------------------------------------ etapa: evaluación (borrador → evaluada)
    def evaluar(self, exp: orq.Expediente) -> orq.Expediente:
        tarea = exp.artefactos["tarea"]
        entrada = entrada_evaluador(tarea)
        corridas = []
        for n in range(1, self.corridas_evaluador + 1):
            res, _ = self._medir("evaluador", self.agentes.evaluar, entrada, cliente=self.contador, exps=[exp])
            meta = res.get("meta", {})
            corridas.append({"n": n, "rub01": res["rub01"], "meta": {
                "modelo_respuesta": str(meta.get("modelo_respuesta") or meta.get("modelo") or modelo_de("evaluador")),
                "request_id": meta.get("request_id"), "fecha": str(meta.get("fecha") or ahora_utc()),
                "intentos": int(meta.get("intentos") or 1), "costo_usd": float(meta.get("costo_usd") or 0.0),
                "avisos": [str(a) for a in meta.get("avisos", [])]}})
            if meta.get("version_mar03"):
                exp.marcas["version_MAR03"] = str(meta["version_mar03"])
        rub, detalle = mediana_rub01([c["rub01"] for c in corridas])
        totales = [int(c["rub01"]["total"]) for c in corridas]
        rango = max(totales) - min(totales)
        inestable = rango >= self.rango_inestable
        entrada_corr = {
            "iteracion": exp.iteraciones + 1, "version_tarea": int(tarea["version"]), "fecha": ahora_utc(),
            "modelo": modelo_de("evaluador"), "version_prompt": self.versiones().get("evaluador", "?"),
            "version_rubrica": rub["version_rubrica"], "corridas": corridas, "totales": totales,
            "rango_total": rango, "rango_inestable": self.rango_inestable, "evaluacion_inestable": inestable,
            "mediana": detalle,
        }
        ruta = self.rutas.de(exp.tarea_id) / "evaluacion_corridas.json"
        doc = json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {"tarea_id": exp.tarea_id, "evaluaciones": []}
        doc["evaluaciones"].append(entrada_corr)
        if errores := validar_corridas(doc):
            raise orq.ArtefactoInvalido("evaluacion_corridas.json no valida (esquema local)", tuple(errores))
        _escribir(ruta, doc)

        exp.marcas["evaluacion_inestable"] = inestable
        exp.marcas["evaluacion_rango_total"] = rango
        exp.marcas["evaluacion_corridas"] = _ruta_marca(ruta)
        evaluacion = {"tarea_id": exp.tarea_id, "fecha": ahora_utc(), "rub01": rub,
                      "reproducibilidad": self.reproducibilidad(exp)}
        if inestable:
            self.evento("evaluacion_inestable", tarea_id=exp.tarea_id, totales=totales, rango=rango)
        return self._transicionar(exp, "evaluada", artefactos={"evaluacion": evaluacion})

    # ------------------------------------------------------------------ diagnóstico
    @staticmethod
    def diagnostico(exp: orq.Expediente) -> str:
        rub = exp.artefactos["evaluacion"]["rub01"]
        r = inv.cumple_umbral_rub01(exp.artefactos["evaluacion"])
        bajos = ", ".join(f"{k}={c['puntaje']}" for k, c in rub["criterios"].items() if c["puntaje"] < 2)
        return (f"RUB01 {rub['total']}/24 (mediana de corridas) tras {exp.iteraciones} evaluaciones; "
                f"no cumple: {'; '.join(r.errores) or 'umbral'}; criterios bajo 2: {bajos or 'ninguno'}")

    # ------------------------------------------------------------------ tramo A
    def procesar_noticia(self, noticia: dict, nivel: str, *, filtrar: bool,
                         llamadas_filtro: list[dict] | None = None) -> orq.Expediente | None:
        """Noticia → (filtro) → 2 candidatos evaluados → mejor candidato iterado hasta el umbral o archivado.
        Devuelve el expediente elegido (en `evaluada` si cumple, `archivada` si no) o None.
        `llamadas_filtro`: el filtro ya corrió antes (selección por puntaje); su gasto se anota igual en los
        expedientes de esta noticia (invariante 8)."""
        nid = noticia.get("id", "?")
        texto = self._texto(nid, noticia.get("url"))
        info = {"noticia_id": nid, "nivel": nivel, "resultado": None}
        self.registro["noticias"].append(info)
        llam_filtro: list[dict] = list(llamadas_filtro or [])
        if filtrar:
            r, llam_filtro = self._medir("filtro", self.agentes.filtrar, noticia, cliente=self.contador)
            noticia = r["noticia"]
            if not noticia["filtro"]["pasa"]:
                info["resultado"] = f"no pasa el filtro ({noticia['filtro']['total']}/10)"
                return None
        elif noticia.get("filtro") and not noticia["filtro"].get("pasa"):
            info["resultado"] = "la noticia trae un filtro que no pasa; no se diseña"
            return None
        r, llam_dis = self._medir("disenador", self.agentes.disenar, noticia, nivel,
                                  cliente=self.contador, texto_noticia=texto)
        exps: list[orq.Expediente] = []
        for tarea in r["candidatos"]:
            tarea = copy.deepcopy(tarea)
            tarea["id"] = self._id_libre(tarea["id"], {e.tarea_id for e in exps})
            exp = orq.nuevo_expediente(tarea, noticia)
            exp.marcas.update({"ciclo_id": self.ciclo_id, "noticia_id": nid, "nivel_objetivo": nivel})
            if texto:
                self._textos[exp.tarea_id] = texto
            exps.append(self._guardar(exp))
        self._anotar_compartido(exps, "disenador", llam_dis)
        if filtrar or llamadas_filtro is not None:
            self._anotar_compartido(exps, "filtro", llam_filtro)
        info["candidatos"] = [e.tarea_id for e in exps]
        if not exps:
            info["resultado"] = "el diseñador no entregó candidatos"
            return None

        evaluados = []
        for e in exps:
            try:
                evaluados.append(self.evaluar(e))
            except TopeAlcanzado:
                raise
            except Exception as err:  # noqa: BLE001 — queda en borrador, se reanuda con --continuar
                self._error(e, "evaluador", err)
        if not evaluados:
            info["resultado"] = "ningún candidato pudo evaluarse"
            return None

        def clave(e):
            ev = e.artefactos["evaluacion"]
            ceros = sum(c["puntaje"] == 0 for c in ev["rub01"]["criterios"].values())
            return (bool(inv.cumple_umbral_rub01(ev)), ev["rub01"]["total"], -ceros)
        elegido = max(evaluados, key=clave)  # en empate, el primero (max conserva el primero)
        for e in evaluados:
            if e is not elegido:
                motivo = (f"candidato no elegido: RUB01 {e.artefactos['evaluacion']['rub01']['total']}/24 frente a "
                          f"{elegido.artefactos['evaluacion']['rub01']['total']}/24 de {elegido.tarea_id} "
                          "(2 candidatos por noticia; se sigue con el mejor)")
                self._archivar(e, motivo)
        info["elegido"] = elegido.tarea_id
        final = self.avanzar(elegido)
        info["resultado"] = final.estado
        return final

    def _id_libre(self, tid: str, usados: set[str]) -> str:
        base, n, cand = tid, 2, tid
        while cand in usados or (self.rutas.expedientes / f"{cand}.json").exists():
            cand, n = f"{base}-{n}", n + 1
        return cand

    def _error(self, exp: orq.Expediente, etapa: str, err: Exception) -> None:
        detalle = {"tarea_id": exp.tarea_id, "estado": exp.estado, "etapa": etapa,
                   "error": f"{type(err).__name__}: {err}"[:2000]}
        if isinstance(err, orq.InvarianteViolada):
            detalle["invariante"] = True
        self.registro["errores"].append(detalle)
        self.evento("error", **detalle, traza=traceback.format_exception_only(type(err), err)[-1][:500])
        exp.marcas["ultimo_error"] = detalle
        self._guardar(exp)

    # ------------------------------------------------------------------ motor de estados
    def avanzar(self, exp: orq.Expediente, revisor: str | None = None) -> orq.Expediente:
        """Lleva el expediente tan lejos como se pueda sin humanos. Errores de agentes: el expediente
        queda en su estado y se registra. TopeAlcanzado se propaga (detiene todo el ciclo)."""
        while exp.estado not in orq.TERMINALES:
            etapa = exp.estado
            try:
                siguiente = self._paso(exp, revisor)
            except TopeAlcanzado:
                self._guardar(exp)
                raise
            except Exception as err:  # noqa: BLE001
                self._error(exp, etapa, err)
                return exp
            if siguiente is None:  # espera a un humano
                return exp
            exp = siguiente
        return exp

    def _paso(self, exp: orq.Expediente, revisor: str | None) -> orq.Expediente | None:
        estado = exp.estado
        if estado == "borrador":
            return self.evaluar(exp)
        if estado == "evaluada":
            return self._tras_evaluar(exp, revisor)
        if estado == "revisada":
            return self._simular(exp)
        if estado == "simulada":
            return self._redactar(exp)
        if estado == "con_guia":
            return self._verificar(exp)
        if estado == "verificada":
            self._bibliotecario(exp)
            self._pendiente(exp, "revision_humana_2")
            return None
        raise orq.TransicionIlegal(f"estado sin etapa: {estado}")

    def _pendiente(self, exp: orq.Expediente, que: str) -> None:
        exp.marcas["pendiente"] = que
        self._guardar(exp)
        ent = {"tarea_id": exp.tarea_id, "pendiente": que, "estado": exp.estado}
        if exp.marcas.get("evaluacion_inestable"):
            ent["evaluacion_inestable"] = True
        self.registro["pendientes_humanos"].append(ent)

    def _preverificar(self, exp: orq.Expediente) -> dict:
        """Verificador sobre la tarea antes de simular (decisión de Carlos para CP2): solo código, costo 0.
        Corrige en la tarea y en la noticia los localizadores corridos ±1 párrafo (advertencia) y anota el
        informe en `trabajo/<id>/preverificacion.json` y en la marca `preverificacion`."""
        from pipeline.agentes.verificador.run import aplicar_localizadores
        art = exp.artefactos
        inf = self.agentes.verificar_tarea(art["tarea"], art.get("noticia"), texto_noticia=self._texto_de(exp))
        _escribir(self.rutas.de(exp.tarea_id) / "preverificacion.json", inf)
        corr = {int(k): v for k, v in (inf.get("localizadores_corregidos") or {}).items()}
        if corr:
            tarea, noticia = aplicar_localizadores(art["tarea"], corr, art.get("noticia"))
            errores = list(inv.validar_contra_esquema(tarea, "tarea").errores)
            if noticia is not None:
                errores += inv.validar_contra_esquema(noticia, "noticia").errores
            if errores:   # invariante 1: no se guarda nada que no valide
                raise orq.ArtefactoInvalido("localizadores corregidos inválidos", tuple(errores))
            art["tarea"] = tarea
            if noticia is not None:
                art["noticia"] = noticia
            exp.marcas.setdefault("localizadores_corregidos", []).append(
                {"fecha": ahora_utc(), "etapa": "preverificacion", "correcciones": {str(k): v for k, v in corr.items()}})
        aceptados = {c for a in exp.marcas.get("hallazgos_aceptados", []) for c in a["hallazgos"]}
        criticos = [f"[{h['invariante']}] {h['ubicacion']}: {h['descripcion']}"
                    for h in inf["hallazgos"] if h["severidad"] == "critico"]
        pendientes = [c for c in criticos if c not in aceptados]
        exp.marcas["preverificacion"] = {"fecha": ahora_utc(), "version_tarea": art["tarea"]["version"],
                                         "aprobado": inf["aprobado"], "criticos": criticos,
                                         "texto_noticia": bool(self._texto_de(exp))}
        if pendientes:
            exp.marcas["hallazgos_tarea"] = pendientes
        inf["bloquea"] = bool(pendientes)   # críticos que ningún revisor aceptó todavía
        self.evento("preverificacion", tarea_id=exp.tarea_id, aprobado=inf["aprobado"], criticos=len(criticos),
                    pendientes=len(pendientes), localizadores_corregidos=len(corr))
        self._guardar(exp)
        return inf

    def _tras_evaluar(self, exp: orq.Expediente, revisor: str | None) -> orq.Expediente | None:
        ev = exp.artefactos["evaluacion"]
        if inv.cumple_umbral_rub01(ev):
            # Un hallazgo sobre la tarea (verificador o verificación previa) espera una decisión humana explícita:
            # nueva versión, archivar o --aceptar-hallazgos. El revisor de esta ejecución no lo resuelve solo.
            if exp.marcas.get("hallazgos_tarea") or self._preverificar(exp)["bloquea"]:
                self._pendiente(exp, "revision_humana_1")
                return None
            if not (revisor and revisor.strip()):
                self._pendiente(exp, "revision_humana_1")
                return None
            exp.marcas.pop("pendiente", None)
            return self._transicionar(exp, "revisada", revisor=revisor.strip())
        if exp.iteraciones >= orq.MAX_ITERACIONES:
            return self._archivar(exp, self.diagnostico(exp))
        noticia = exp.artefactos.get("noticia")
        if noticia is None:
            raise ErrorEtapa("el expediente no trae la noticia: no se puede iterar el diseño")
        r, _ = self._medir("disenador", self.agentes.iterar, exp.artefactos["tarea"], ev, noticia,
                           cliente=self.contador, texto_noticia=self._texto_de(exp), exps=[exp])
        nueva = copy.deepcopy(r["tarea"])
        if nueva["id"] != exp.tarea_id:
            raise ErrorEtapa(f"la iteración cambió el id de la tarea ({nueva['id']!r})")
        exp.marcas.setdefault("atencion_mejoras", []).append(r.get("atencion_mejoras", []))
        return self._transicionar(exp, "borrador", artefactos={"tarea": nueva},
                                  motivo=f"iteración: RUB01 {ev['rub01']['total']}/24 bajo el umbral")

    # ------------------------------------------------------------------ tramo B
    def _simular(self, exp: orq.Expediente) -> orq.Expediente:
        tarea = exp.artefactos["tarea"]
        r = inv.verificar_aislamiento(inv.vista_estudiante(tarea), tarea)   # invariante 6
        if not r:
            raise orq.InvarianteViolada("Invariante 6: la vista de estudiante filtra task_space", r.errores)
        # Verificación previa (CP2): si la tarea tiene un hallazgo crítico no se gasta en simular. Expedientes que
        # llegaron a `revisada` antes de esta regla (p. ej. que-tan-renida-fue) también pasan por aquí.
        if self._preverificar(exp)["bloquea"]:
            raise ErrorEtapa("la verificación previa encontró hallazgos críticos en la tarea; no se simula: "
                             + "; ".join(exp.marcas["hallazgos_tarea"])[:900])
        tarea = exp.artefactos["tarea"]   # con los localizadores corregidos, si los hubo
        if "trazas_resumen" in exp.artefactos:   # volvió de con_guia por un hallazgo ya resuelto: misma simulación
            self.evento("simulacion_reutilizada", tarea_id=exp.tarea_id, origen=exp.tarea_id)
            return self._transicionar(exp, "simulada", artefactos={
                "evaluacion": self._evaluacion_actualizada(exp, exp.artefactos["trazas_resumen"])})
        if previo := self._simulacion_reutilizable(exp):
            return self._reutilizar_simulacion(exp, previo)
        d = self.rutas.de(exp.tarea_id)
        res, _ = self._medir("simulador", self.agentes.simular, tarea, d, cliente=self.contador,
                             presupuesto_usd=self.contador.restante(), exps=[exp])
        if res.get("costo_externo_usd"):
            self.contador.sumar_externo(res["costo_externo_usd"], "simulador_externo")
        trazas = res.get("trazas")
        if res.get("errores"):
            raise ErrorEtapa(f"corridas con error: {res['errores'][:3]}")
        if not trazas or trazas.get("corridas") != self.corridas_simulador:
            raise ErrorEtapa(f"se esperaban {self.corridas_simulador} corridas y hay "
                             f"{trazas.get('corridas') if trazas else 0}")
        exp.marcas["simulador_manifiesto"] = res.get("manifiesto") or {}
        exp.marcas["dir_transcripciones"] = _ruta_marca(res.get("dir_transcripciones"))
        if res.get("avisos"):
            exp.marcas["avisos_simulador"] = list(res["avisos"])
        return self._transicionar(exp, "simulada", artefactos={
            "trazas_resumen": trazas, "evaluacion": self._evaluacion_actualizada(exp, trazas)})

    # Lo que el simulador entrega de verdad a los estudiantes simulados: enunciado y foto (sim.py no sirve los
    # recursos "a solicitud", decisiones.md · Para CP2 punto 2). Si eso no cambió, la simulación sigue valiendo.
    _VISTA_SIMULADA = ("enunciado_es", "foto_descripcion")

    def _simulacion_reutilizable(self, exp: orq.Expediente) -> orq.Expediente | None:
        origen = exp.marcas.get("reusar_simulacion_de")
        if not origen:
            return None
        previo = orq.cargar(origen, self.rutas.expedientes)
        t_new, t_old = exp.artefactos["tarea"]["estudiante"], previo.artefactos["tarea"]["estudiante"]
        if "trazas_resumen" not in previo.artefactos or any(t_new[k] != t_old[k] for k in self._VISTA_SIMULADA):
            self.evento("simulacion_no_reutilizable", tarea_id=exp.tarea_id, origen=origen)
            return None
        return previo

    def _reutilizar_simulacion(self, exp: orq.Expediente, previo: orq.Expediente) -> orq.Expediente:
        trazas = copy.deepcopy(previo.artefactos["trazas_resumen"])
        trazas["tarea_id"] = exp.tarea_id
        for clave in ("simulador_manifiesto", "dir_transcripciones", "avisos_simulador"):
            if clave in previo.marcas:
                exp.marcas[clave] = copy.deepcopy(previo.marcas[clave])
        # invariante 8: modelos del simulador de la corrida reutilizada; el costo ya se imputó a `origen`
        for ag in ("simulador", "simulador_codificador"):
            if ent := previo.marcas.get("agentes", {}).get(ag):
                exp.marcas.setdefault("agentes", {})[ag] = {**copy.deepcopy(ent), "costo_usd": 0.0, "llamadas": 0}
        exp.marcas["simulacion_reutilizada_de"] = previo.tarea_id
        self.evento("simulacion_reutilizada", tarea_id=exp.tarea_id, origen=previo.tarea_id)
        return self._transicionar(exp, "simulada", artefactos={
            "trazas_resumen": trazas, "evaluacion": self._evaluacion_actualizada(exp, trazas)})

    def _revision_1(self, exp: orq.Expediente) -> dict:
        h = next(h for h in reversed(exp.historial) if h["a"] == "revisada")
        return {"revisor": h["revisor"], "fecha": h["fecha"][:10]}

    def _redactar(self, exp: orq.Expediente) -> orq.Expediente:
        art = exp.artefactos
        tarea, trazas = art["tarea"], art["trazas_resumen"]
        marca = exp.marcas.get("dir_transcripciones") or ""
        trans = cargar_transcripciones(_ruta_de_marca(marca) if marca else "")
        contexto = {"puntaje_rub01": art["evaluacion"]["rub01"]["total"], "revision_humana_1": self._revision_1(exp),
                    "fecha": date.today().isoformat(), "version": tarea["version"]}
        if base := exp.marcas.get("guia_base_de"):  # nueva versión de la tarea: la guía anterior es la base
            previo = orq.cargar(base, self.rutas.expedientes)
            if "guia" in previo.artefactos:
                contexto["guia_base"] = previo.artefactos["guia"]
                contexto["cambios"] = exp.marcas.get("origen", "")
        if rev2 := exp.marcas.get("revision_2"):  # guía rehecha por la revisión humana 2
            contexto.update({"observaciones_revision": rev2["observaciones"], "version": rev2["version_guia"],
                             "cambios": rev2["cambios"]})
        r, _ = self._medir("redactor", self.agentes.redactar, tarea, trazas, trans, contexto, cliente=self.contador,
                           texto_noticia=self._texto_de(exp), exps=[exp])
        return self._transicionar(exp, "con_guia", artefactos={
            "guia": r["guia"], "evaluacion": self._evaluacion_actualizada(exp)})

    def _ilustrar(self, exp: orq.Expediente) -> None:
        """El ícono no bloquea: si falla, queda anotado para la revisión humana 2."""
        d = self.rutas.de(exp.tarea_id)
        try:
            s, _ = self._medir("ilustrador", self.agentes.ilustrar, exp.artefactos["tarea"], cliente=self.contador,
                               exps=[exp])
        except TopeAlcanzado:
            raise
        except Exception as err:  # noqa: BLE001
            exp.marcas["icono"] = None
            exp.marcas["aviso_ilustrador"] = f"{type(err).__name__}: {err}"[:500]
            self.evento("aviso", tarea_id=exp.tarea_id, etapa="ilustrador", detalle=exp.marcas["aviso_ilustrador"])
            return
        _escribir(d / "icono.svg", s["svg"])
        _escribir(d / "ilustrador.json", s)
        exp.marcas["icono"] = _ruta_marca(d / "icono.svg")

    def _verificar(self, exp: orq.Expediente) -> orq.Expediente:
        if "icono" not in exp.marcas:   # ilustrador (orden: redactor → ilustrador → verificador); una vez por tarea
            self._ilustrar(exp)
            self._guardar(exp)
        art = exp.artefactos
        inf, _ = self._medir("verificador", self.agentes.verificar, art["tarea"], art["guia"], art["trazas_resumen"],
                             art.get("noticia"), cliente=self.contador,
                             texto_noticia=self._texto_de(exp), exps=[exp])
        from pipeline.agentes.verificador.run import aplicar_localizadores, hallazgos_sobre_tarea, localizadores_corregidos
        n = exp.marcas.get("rechazos_verificador", 0)
        _escribir(self.rutas.de(exp.tarea_id) / f"verificacion_{n + 1}.json", inf)
        fmt = lambda h: f"[{h['invariante']}] {h['ubicacion']}: {h['descripcion']}"  # noqa: E731
        aceptados = {c for a in exp.marcas.get("hallazgos_aceptados", []) for c in a["hallazgos"]}
        pendientes = [h for h in inf["hallazgos"] if h["severidad"] == "critico" and fmt(h) not in aceptados]
        if inf["aprobado"] or not pendientes:   # solo quedan hallazgos que un revisor ya aceptó
            if not inf["aprobado"]:
                exp.marcas["verificada_con_hallazgos_aceptados"] = True
            nuevos = {"evaluacion": self._evaluacion_actualizada(exp)}
            if corr := localizadores_corregidos(inf):   # localizador corrido ±1 párrafo: advertencia y se corrige
                nuevos["tarea"], noticia = aplicar_localizadores(art["tarea"], corr, art.get("noticia"))
                if noticia is not None:
                    nuevos["noticia"] = noticia
                exp.marcas.setdefault("localizadores_corregidos", []).append(
                    {"fecha": ahora_utc(), "etapa": "verificador", "correcciones": {str(k): v for k, v in corr.items()}})
            return self._transicionar(exp, "verificada", artefactos=nuevos)
        criticos = [fmt(h) for h in pendientes]
        resumen = "; ".join(criticos)[:900] or "rechazo sin hallazgos críticos listados"
        if sobre_tarea := hallazgos_sobre_tarea(pendientes):
            # Rehacer la guía no corrige la tarea: vuelve a `evaluada` con el hallazgo (no se archiva ni cuenta como
            # rechazo de guía). Lo resuelve la revisión humana 1: nueva versión, archivar o --aceptar-hallazgos.
            exp.marcas["hallazgos_tarea"] = [fmt(h) for h in sobre_tarea]
            exp = self._transicionar(exp, "evaluada", motivo=f"el verificador encontró hallazgos sobre la tarea: {resumen}",
                                     artefactos={"evaluacion": self._evaluacion_actualizada(exp)})
            return exp   # el motor sigue en `evaluada`: _tras_evaluar ve `hallazgos_tarea` y lo deja pendiente
        n += 1
        exp.marcas["rechazos_verificador"] = n
        if n >= MAX_RECHAZOS_VERIFICADOR:
            return self._archivar(exp, f"el verificador rechazó la guía {n} veces: {resumen}")
        return self._transicionar(exp, "simulada", motivo=f"verificador rechaza la guía (rechazo {n}): {resumen}",
                                  artefactos={"evaluacion": self._evaluacion_actualizada(exp)})

    def _bibliotecario(self, exp: orq.Expediente) -> None:
        if exp.marcas.get("bibliotecario_dry_run", {}).get("ok"):
            return
        art = exp.artefactos
        try:
            r = self.agentes.publicar(art["tarea"], art["guia"], art["evaluacion"], art["trazas_resumen"],
                                      texto_noticia=self._texto_de(exp))
            exp.marcas["bibliotecario_dry_run"] = {"ok": True, "ruta": r.get("ruta"), "rama": r.get("rama")}
            _escribir(self.rutas.de(exp.tarea_id) / "bibliotecario_dry_run.txt", "\n".join(r.get("lineas", [])) + "\n")
        except Exception as err:  # noqa: BLE001 — no cambia el estado; lo ve la revisión humana 2
            exp.marcas["bibliotecario_dry_run"] = {"ok": False, "error": f"{type(err).__name__}: {err}"[:1000]}
        self.evento("bibliotecario_dry_run", tarea_id=exp.tarea_id, **exp.marcas["bibliotecario_dry_run"])
        self._guardar(exp)

    # ------------------------------------------------------------------ órdenes
    def _tramo_a_con_seleccion(self, noticias: list[dict], max_tareas: int, nivel: str | None) -> None:
        """Tramo A con el explorador: filtra todas las aceptadas, las ordena con `orden_de_seleccion` y procesa
        en ese orden las que caben en las cuotas de MED01, hasta `max_tareas` tareas en `evaluada`.
        Una cuota se consume solo con una tarea lograda: si la noticia de un medio termina archivada, el
        siguiente candidato de ese medio sigue disponible. Todo queda en `registro["noticias"]` y `["seleccion"]`."""
        reglas = self.seleccion if self.seleccion is not None else reglas_seleccion()
        cuota_medio = reglas.get("cuota_por_medio")
        cuotas_area = reglas.get("cuotas_por_area") or {}

        def ficha(n: dict) -> dict:
            return {"medio_id": n.get("medio_id"), "area": n.get("area"), "filtro_total": n["filtro"]["total"]}

        pasan: list[dict] = []
        llamadas: dict[str, list[dict]] = {}
        for noticia in noticias:
            try:
                r, llam = self._medir("filtro", self.agentes.filtrar, noticia, cliente=self.contador)
            except TopeAlcanzado:
                raise
            except Exception as err:  # noqa: BLE001 — una noticia que falla en el filtro no detiene el ciclo
                self.registro["errores"].append({"noticia_id": noticia.get("id"), "etapa": "filtro",
                                                 "error": f"{type(err).__name__}: {err}"[:2000]})
                continue
            n = r["noticia"]
            if not n["filtro"]["pasa"]:
                self.registro["noticias"].append({"noticia_id": n.get("id", "?"), "nivel": None, **ficha(n),
                                                  "resultado": f"no pasa el filtro ({n['filtro']['total']}/10)"})
                continue
            pasan.append(n)
            llamadas[n.get("id", "?")] = llam
        medios = list(reglas.get("medios") or [])
        orden = orden_de_seleccion(pasan, medios, self.semana)
        puesto_de = {id(n): k for k, n in enumerate(orden, start=1)}
        # Área de turno (decisión de Carlos, 2026-12-10): un cupo del ciclo va al área con menos tareas publicadas
        # que tenga alguna noticia que pase el filtro, aunque otras áreas tengan mejor puntaje. Se prueban hasta
        # `intentos` noticias de esa área; si ninguna llega a `evaluada`, el cupo vuelve al orden general.
        turno = reglas.get("area_de_turno")
        info_turno = None
        reservadas: list[dict] = []
        if turno and max_tareas >= 1:
            deficit = orden_por_deficit(turno.get("publicadas") or {})
            area_turno = next((a for a in deficit if any(n.get("area") == a for n in orden)), None)
            info_turno = {"criterio": "déficit del catálogo: menos tareas publicadas; en empate, más tiempo sin publicar",
                          "orden_por_deficit": deficit, "area": area_turno, "intentos": 0, "tarea_lograda": False}
            if area_turno is not None:
                reservadas = [n for n in orden if n.get("area") == area_turno][:max(int(turno.get("intentos", 2)), 1)]
        probadas_en_turno: set[int] = set()
        turno_cumplido = False

        def cola():
            """Primero las reservadas del área de turno, hasta que una llegue a `evaluada`; después el orden
            general, sin las ya probadas. Las reservadas que no se llegaron a probar siguen en su puesto."""
            for r in reservadas:
                if turno_cumplido:
                    break
                probadas_en_turno.add(id(r))
                yield r, True
            for r in orden:
                if id(r) not in probadas_en_turno:
                    yield r, False

        por_medio: dict[str, int] = {}
        por_area: dict[str, int] = {}
        listas = 0
        for n, es_turno in cola():
            puesto = puesto_de[id(n)]
            nid, area = n.get("id", "?"), n.get("area")
            medio = MISMO_MEDIO.get(n.get("medio_id"), n.get("medio_id"))
            motivo = None
            if listas >= max_tareas:
                motivo = f"no procesada: el ciclo ya juntó {max_tareas} tarea(s)"
            elif cuota_medio is not None and por_medio.get(medio, 0) >= cuota_medio:
                motivo = f"omitida: cuota por medio ({medio})"
            elif area in cuotas_area and por_area.get(area, 0) >= cuotas_area[area]:
                motivo = f"omitida: cuota por área ({area})"
            if motivo:
                self.registro["noticias"].append({"noticia_id": nid, "nivel": None, **ficha(n), "puesto": puesto,
                                                  "resultado": motivo})
                continue
            if es_turno:
                info_turno["intentos"] += 1
            niv = nivel or NIVELES_ROTACION[listas % len(NIVELES_ROTACION)]
            antes = len(self.registro["noticias"])
            try:
                exp = self.procesar_noticia(n, niv, filtrar=False, llamadas_filtro=llamadas.get(nid, []))
            except TopeAlcanzado:
                raise
            except Exception as err:  # noqa: BLE001 — la noticia falla; el ciclo sigue
                self.registro["errores"].append({"noticia_id": nid, "etapa": "noticia",
                                                 "error": f"{type(err).__name__}: {err}"[:2000]})
                continue
            finally:
                for info in self.registro["noticias"][antes:]:
                    info.update(ficha(n), puesto=puesto, **({"cupo": "area_de_turno"} if es_turno else {}))
            if exp is not None and exp.estado == "evaluada":
                listas += 1
                por_medio[medio] = por_medio.get(medio, 0) + 1
                por_area[area] = por_area.get(area, 0) + 1
                if es_turno:
                    turno_cumplido = True
                    info_turno.update(tarea_lograda=True, tarea_id=exp.tarea_id)
        self.registro["seleccion"] = {
            "criterio": "puntaje del filtro (mayor primero); empates: medio barajado por semana ISO (hash de "
                        "semana y medio; los 3 primeros de la semana anterior van al final), fecha más reciente, "
                        "orden del explorador"
                        + ("; un cupo reservado para el área de turno" if info_turno else ""),
            "version_med01": reglas.get("version_med01"), "cuota_por_medio": cuota_medio,
            "cuotas_por_area": cuotas_area, "filtradas": len(noticias), "pasan_el_filtro": len(pasan),
            "orden_de_medios": orden_de_medios(medios, self.semana),
            "tareas_por_medio": por_medio, "tareas_por_area": por_area,
            **({"area_de_turno": info_turno} if info_turno else {})}

    @_con_cierre_de_emergencia
    def correr(self, *, noticias: list[dict] | None = None, max_tareas: int = 3, nivel: str | None = None,
               filtrar: bool | None = None, textos: Mapping[str, str] | None = None) -> dict:
        """Tramo A. `noticias` None = explorador (y filtro). Con noticias, el filtro es opcional."""
        self._textos.update(textos or {})
        self.registro["orden"] = "tramo_a"
        self.registro["parametros"].update({"max_tareas": max_tareas, "nivel": nivel,
                                            "origen": "explorador" if noticias is None else "archivo"})
        try:
            self.contador.verificar()
            if noticias is None:
                res, _ = self._medir("explorador", self.agentes.explorar, cliente=self.contador,
                                     tope_usd=self.contador.restante())
                noticias = list(res.get("noticias", []))
                self.registro["explorador"] = {"aceptadas": len(noticias), "descartadas": len(res.get("descartes", []))}
                filtrar = True if filtrar is None else filtrar
                if filtrar:   # origen explorador: filtro a todas, orden por puntaje y cuotas de MED01
                    self._tramo_a_con_seleccion(noticias, max_tareas, nivel)
                    return self._cerrar()
            filtrar = bool(filtrar)
            listas = 0
            for i, noticia in enumerate(noticias):
                if listas >= max_tareas:
                    break
                niv = nivel or NIVELES_ROTACION[i % len(NIVELES_ROTACION)]
                try:
                    exp = self.procesar_noticia(noticia, niv, filtrar=filtrar)
                except TopeAlcanzado:
                    raise
                except Exception as err:  # noqa: BLE001 — la noticia falla; el ciclo sigue
                    self.registro["errores"].append({"noticia_id": noticia.get("id"), "etapa": "noticia",
                                                     "error": f"{type(err).__name__}: {err}"[:2000]})
                    continue
                if exp is not None and exp.estado == "evaluada":
                    listas += 1
        except TopeAlcanzado as e:
            self._detener(e)
        return self._cerrar()

    @_con_cierre_de_emergencia
    def continuar(self, ids: list[str], *, revisor: str | None = None,
                  textos: Mapping[str, str] | None = None, aceptar_hallazgos: bool = False,
                  hasta_evaluada: bool = False) -> dict:
        """Tramo B (o reanudación). `revisor` aprueba la revisión humana 1 de estos expedientes.
        `aceptar_hallazgos`: el revisor leyó los hallazgos del verificador sobre la tarea y decide seguir igual.
        `hasta_evaluada`: reanuda borradores (evaluador e iteraciones del diseñador) y se detiene en `evaluada`,
        pendiente de la revisión humana 1; no admite revisor ni expedientes más allá de `evaluada`."""
        if hasta_evaluada and (revisor or aceptar_hallazgos):
            raise ValueError("hasta_evaluada no marca la revisión humana 1: va sin revisor ni aceptar_hallazgos")
        self._textos.update(textos or {})
        self.registro["orden"] = "hasta_evaluada" if hasta_evaluada else "tramo_b"
        self.registro["parametros"].update({"ids": list(ids), "revisor": revisor,
                                            "aceptar_hallazgos": aceptar_hallazgos,
                                            **({"hasta_evaluada": True} if hasta_evaluada else {})})
        try:
            self.contador.verificar()
            for tid in ids:
                exp = orq.cargar(tid, self.rutas.expedientes)
                if exp.estado in orq.TERMINALES:
                    self.registro["errores"].append({"tarea_id": tid, "error": f"expediente en {exp.estado}"})
                    continue
                if hasta_evaluada:
                    if exp.estado not in ("borrador", "evaluada"):
                        self.registro["errores"].append({"tarea_id": tid, "error": f"hasta_evaluada exige `borrador` "
                                                         f"o `evaluada`, está en {exp.estado}"})
                        continue
                    self.avanzar(exp)   # sin revisor: _tras_evaluar lo deja pendiente de la revisión humana 1
                    continue
                if exp.marcas.get("hallazgos_tarea"):
                    if not (aceptar_hallazgos and revisor and revisor.strip()):
                        self.registro["errores"].append({"tarea_id": tid, "error": "tiene hallazgos del verificador "
                                                         "sobre la tarea: nueva versión, --archivar o "
                                                         "--aceptar-hallazgos con --revisor"})
                        continue
                    exp.marcas.setdefault("hallazgos_aceptados", []).append(
                        {"revisor": revisor.strip(), "fecha": ahora_utc(), "hallazgos": exp.marcas.pop("hallazgos_tarea")})
                    exp.marcas.pop("preverificacion", None)
                    self._guardar(exp)
                if exp.estado == "evaluada" and inv.cumple_umbral_rub01(exp.artefactos["evaluacion"]) and not revisor:
                    self.registro["errores"].append({"tarea_id": tid, "error": "evaluada: falta --revisor "
                                                     "(revisión humana 1)"})
                    continue
                self.avanzar(exp, revisor)
        except TopeAlcanzado as e:
            self._detener(e)
        return self._cerrar()

    @_con_cierre_de_emergencia
    def nueva_version(self, mejoras: Mapping[str, list[dict]], *, motivo: str = "revisión humana") -> dict:
        """Nueva versión de tareas ya trabajadas (`verificada`, `evaluada`, ...): el diseñador itera con
        `mejoras` [{criterio, mejora_minima}] y la v+1 abre un expediente propio (`<id>-v<n>`), que se evalúa
        y queda pendiente de la revisión humana 1. Marca `reusar_simulacion_de` (se reutiliza si enunciado y
        foto no cambian) y `guia_base_de` (el redactor parte de la guía anterior). El expediente anterior no
        se toca."""
        self.registro["orden"] = "nueva_version"
        self.registro["parametros"].update({"ids": list(mejoras), "motivo": motivo})
        try:
            self.contador.verificar()
            for tid, mej in mejoras.items():
                previo = orq.cargar(tid, self.rutas.expedientes)
                tarea, noticia = previo.artefactos["tarea"], previo.artefactos.get("noticia")
                ev = copy.deepcopy(previo.artefactos["evaluacion"])
                ev["rub01"]["mejoras"] = list(mej)
                try:
                    r, llam = self._medir("disenador", self.agentes.iterar, tarea, ev, noticia or tarea["noticia"],
                                          cliente=self.contador, texto_noticia=self._texto_de(previo))
                except TopeAlcanzado:
                    raise
                except Exception as err:  # noqa: BLE001
                    self.registro["errores"].append({"tarea_id": tid, "etapa": "nueva_version",
                                                     "error": f"{type(err).__name__}: {err}"[:500]})
                    continue
                nueva = copy.deepcopy(r["tarea"])
                nueva["id"] = f"{re.sub(r'-v[0-9]+$', '', tid)}-v{nueva['version']}"
                exp = orq.nuevo_expediente(nueva, noticia)
                exp.marcas.update({"ciclo_id": self.ciclo_id, "noticia_id": previo.marcas.get("noticia_id"),
                                   "nivel_objetivo": previo.marcas.get("nivel_objetivo"),
                                   "origen": f"v{nueva['version']} de {tid} ({motivo})", "version_de": tid,
                                   # si la versión anterior no llegó a simularse o a tener guía, se hereda su origen
                                   "reusar_simulacion_de": tid if "trazas_resumen" in previo.artefactos
                                   else previo.marcas.get("reusar_simulacion_de"),
                                   "guia_base_de": tid if "guia" in previo.artefactos
                                   else previo.marcas.get("guia_base_de"),
                                   "atencion_mejoras": r.get("atencion_mejoras", [])})
                if (texto := self._textos.get(tid)) is not None:
                    self._textos[exp.tarea_id] = texto
                self._anotar_agente(exp, "disenador", llam)
                self._guardar(exp)
                self.avanzar(exp)
        except TopeAlcanzado as e:
            self._detener(e)
        return self._cerrar()

    @_con_cierre_de_emergencia
    def version_sin_cambios(self, ids: list[str], *, motivo: str) -> dict:
        """Rescate de una tarea archivada (o detenida) por un falso rechazo: v+1 con el MISMO contenido, sin API.

        No llama al diseñador ni al evaluador: la tarea es idéntica salvo `id`, `version` y los localizadores que
        corrija la verificación previa, así que hereda la evaluación RUB01 de la versión anterior (invariante 2 sobre
        el mismo texto). Marca `reusar_simulacion_de` y `guia_base_de` como `--nueva-version`. Queda en `evaluada`,
        pendiente de la revisión humana 1. El expediente anterior no se toca."""
        self.registro["orden"] = "version_sin_cambios"
        self.registro["parametros"].update({"ids": list(ids), "motivo": motivo})
        for tid in ids:
            previo = orq.cargar(tid, self.rutas.expedientes)
            ev_previa = previo.artefactos.get("evaluacion")
            if not ev_previa or not inv.cumple_umbral_rub01(ev_previa):
                self.registro["errores"].append({"tarea_id": tid, "error": "sin evaluación que cumpla el umbral"})
                continue
            tarea = copy.deepcopy(previo.artefactos["tarea"])
            tarea["version"] = int(tarea["version"]) + 1
            tarea["id"] = f"{re.sub(r'-v[0-9]+$', '', tid)}-v{tarea['version']}"
            if (self.rutas.expedientes / f"{tarea['id']}.json").exists():
                self.registro["errores"].append({"tarea_id": tid, "error": f"ya existe {tarea['id']}"})
                continue
            exp = orq.nuevo_expediente(tarea, previo.artefactos.get("noticia"))
            exp.marcas.update({k: copy.deepcopy(previo.marcas[k]) for k in ("noticia_id", "nivel_objetivo", "agentes",
                                                                             "version_MAR03") if k in previo.marcas})
            exp.marcas.update({
                "ciclo_id": self.ciclo_id, "origen": f"v{tarea['version']} de {tid} sin cambios ({motivo})",
                "version_de": tid, "evaluacion_heredada_de": tid,
                "evaluacion_corridas": previo.marcas.get("evaluacion_corridas"),
                "reusar_simulacion_de": tid if "trazas_resumen" in previo.artefactos
                else previo.marcas.get("reusar_simulacion_de"),
                "guia_base_de": tid if "guia" in previo.artefactos else previo.marcas.get("guia_base_de")})
            if (texto := self._textos.get(tid)) is not None:
                self._textos[exp.tarea_id] = texto
            self._guardar(exp)
            ev = {"tarea_id": exp.tarea_id, "fecha": ahora_utc(), "rub01": copy.deepcopy(ev_previa["rub01"])}
            ev["reproducibilidad"] = self.reproducibilidad(exp)
            exp = self._transicionar(exp, "evaluada", artefactos={"evaluacion": ev},
                                     motivo=f"evaluación heredada de {tid}: mismo contenido")
            self.avanzar(exp)   # verificación previa (corrige localizadores) y queda pendiente de la revisión 1
        return self._cerrar()

    @_con_cierre_de_emergencia
    def archivar(self, ids: list[str], *, motivo: str, revisor: str) -> dict:
        """Archivo humano con motivo y revisor (GOB01 §2). Sin API (costo 0). Desde cualquier estado no terminal:
        en `borrador` o `evaluada` es la revisión humana 1 negativa (marca `revision_humana_1`); más adelante
        (p. ej. una versión intermedia reemplazada por la publicada) queda la marca `archivo_humano`. Los
        terminales se informan como error y no se tocan. Archivar no borra artefactos ni `trabajo/<id>/`: las
        versiones posteriores que apuntan a este expediente (`reusar_simulacion_de`, `guia_base_de`) lo siguen
        leyendo."""
        if not (revisor and revisor.strip()) or not (motivo and motivo.strip()):
            raise ValueError("archivar exige `revisor` y `motivo` (revisión humana 1)")
        self.registro["orden"] = "archivar"
        self.registro["parametros"].update({"ids": list(ids), "revisor": revisor, "motivo": motivo})
        for tid in ids:
            exp = orq.cargar(tid, self.rutas.expedientes)
            if exp.estado in orq.TERMINALES:
                self.registro["errores"].append({"tarea_id": tid, "error": f"archivar: el expediente ya está en "
                                                 f"{exp.estado} (terminal)"})
                continue
            exp.marcas.pop("pendiente", None)
            marca = {"revisor": revisor.strip(), "fecha": ahora_utc(), "motivo": motivo.strip()}
            if exp.estado in ("borrador", "evaluada"):
                exp.marcas["revision_humana_1"] = {"resultado": "negativa", **marca}
            else:
                exp.marcas["archivo_humano"] = {"estado_previo": exp.estado, **marca}
            self._archivar(exp, f"{motivo.strip()} ({revisor.strip()})")
        return self._cerrar()

    @_con_cierre_de_emergencia
    def rehacer_guia(self, observaciones: Mapping[str, list[str]], *, revisor: str) -> dict:
        """La revisión humana 2 rechaza la guía: `verificada → simulada` y se reescribe desde las mismas trazas
        con las observaciones del revisor. La guía conserva la versión de la tarea; sube la revisión de la guía
        (`marcas.revision_2.revision_guia`, 2 en el primer rechazo) y queda en `ficha.cambios`. Luego ilustrador, verificador y bibliotecario en
        dry-run; el expediente vuelve a quedar pendiente de la revisión humana 2."""
        if not (revisor and revisor.strip()):
            raise ValueError("rehacer la guía exige `revisor` (revisión humana 2)")
        self.registro["orden"] = "rehacer_guia"
        self.registro["parametros"].update({"ids": list(observaciones), "revisor": revisor})
        try:
            self.contador.verificar()
            for tid, obs in observaciones.items():
                exp = orq.cargar(tid, self.rutas.expedientes)
                if exp.estado != "verificada":
                    self.registro["errores"].append(
                        {"tarea_id": tid, "error": f"rehacer guía exige `verificada`, está en {exp.estado}"})
                    continue
                # La guía es de una versión de la tarea: `guia.version` = `tarea.version` (lo exige el bibliotecario).
                # La revisión de la guía dentro de esa versión (1 = la original) va en la marca y en ficha.cambios;
                # el contrato `guia` no tiene un campo propio para ella.
                previa = exp.marcas.get("revision_2") or {}
                rev = int(previa.get("revision_guia") or (2 if previa else 1)) + 1
                exp.marcas["revision_2"] = {"revisor": revisor, "fecha": ahora_utc(), "observaciones": list(obs),
                                            "version_guia": int(exp.artefactos["tarea"]["version"]),
                                            "revision_guia": rev,
                                            "cambios": f"rev. {rev} de la guía: correcciones de la revisión humana 2 "
                                                       f"({revisor})"}
                exp.marcas.pop("pendiente", None)
                exp.marcas.pop("bibliotecario_dry_run", None)   # la guía nueva vuelve a pasar el ensayo
                exp = self._transicionar(exp, "simulada", revisor=revisor, motivo=(
                    f"revisión humana 2 rechaza la guía rev. {rev - 1} ({len(obs)} observaciones)"))
                self.avanzar(exp)
        except TopeAlcanzado as e:
            self._detener(e)
        return self._cerrar()

    def _detener(self, e: TopeAlcanzado) -> None:
        self.registro["detenido_por_tope"] = True
        self.registro["motivo_detencion"] = str(e)
        self.evento("detencion_por_tope", detalle=str(e))

    def _cierre_de_emergencia(self, err: BaseException) -> None:
        if self.registro.get("fin") is not None:   # _cerrar ya corrió: el gasto está persistido
            return
        if "orden" not in self.registro and self.contador.total == 0:   # falló la validación previa: no hay nada que cerrar
            return
        self.registro["terminado_con_error"] = True
        self.registro["errores"].append({"etapa": "ciclo", "error": f"{type(err).__name__}: {err}"[:2000]})
        try:
            self._cerrar()
        except Exception:  # noqa: BLE001 — no tapar la excepción original
            traceback.print_exc()

    def _cerrar(self) -> dict:
        self.registro["fin"] = ahora_utc()
        self.registro["gasto"] = {"ciclo_usd": round(self.contador.total, 6),
                                  "semana_usd": self.contador.gastado_semana,
                                  "limite_usd": round(self.contador.limite_usd, 6),
                                  "llamadas": len(self.contador.registro)}
        registrar_gasto_semana(self.rutas.gasto_semanal, self.semana, self.ciclo_id, self.contador.total)
        ruta = _escribir(self.rutas.ciclos / f"{self.ciclo_id}.json", self.registro)
        self.registro["archivo"] = str(ruta)
        return self.registro


# =========================================================================== CLI
def _leer_noticias(rutas: list[str]) -> list[dict]:
    out: list[dict] = []
    for r in rutas:
        d = json.loads(Path(r).read_text(encoding="utf-8"))
        if isinstance(d, list):
            out += d
        elif isinstance(d, dict) and "noticias" in d:   # salida del explorador
            out += d["noticias"]
        elif isinstance(d, dict) and "noticia" in d and "id" not in d:   # caso de evals
            out.append(d["noticia"])
        else:
            out.append(d)
    for n in out:
        r = inv.validar_contra_esquema(n, "noticia")
        if not r:
            raise SystemExit(f"noticia {n.get('id')!r} no valida contra contratos/noticia.schema.json: {r.errores[:3]}")
    return out


def _resumen(reg: dict) -> str:
    L = [f"ciclo {reg['ciclo_id']} ({reg.get('orden')}) · gasto ciclo {reg['gasto']['ciclo_usd']:.4f} USD · "
         f"semana {reg['gasto']['semana_usd']:.4f}/{reg['gasto']['limite_usd']:.2f} USD"]
    if reg["detenido_por_tope"]:
        L.append(f"DETENIDO POR TOPE: {reg.get('motivo_detencion')}")
    for tid, est in reg["expedientes"].items():
        L.append(f"  {tid}: {est}")
    sel = reg.get("seleccion")
    if sel:
        medios = ", ".join(f"{m} ({k})" for m, k in sel["tareas_por_medio"].items()) or "ninguno"
        L.append(f"  selección: {sel['pasan_el_filtro']} de {sel['filtradas']} noticias pasan el filtro · "
                 f"tareas por medio: {medios}")
    for p in reg["pendientes_humanos"]:
        extra = " · EVALUACIÓN INESTABLE (ver evaluacion_corridas.json)" if p.get("evaluacion_inestable") else ""
        L.append(f"  pendiente {p['pendiente']}: {p['tarea_id']}{extra}")
    for e in reg["errores"]:
        L.append(f"  error: {json.dumps(e, ensure_ascii=False)[:300]}")
    L.append(f"registro: {reg.get('archivo')}")
    return "\n".join(L)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m pipeline.ciclo", description=__doc__.split("\n")[0],
                                 epilog="Ver el docstring del módulo para los dos tramos.")
    ap.add_argument("--noticia", nargs="+", metavar="ARCHIVO.json",
                    help="noticia(s) del contrato `noticia` (salta el explorador; el filtro solo con --con-filtro)")
    ap.add_argument("--con-filtro", action="store_true", help="con --noticia: pasa igual por el filtro")
    ap.add_argument("--texto-noticia", metavar="ARCHIVO.txt",
                    help="texto de la noticia (solo en memoria, invariante 3); con una sola noticia o un solo id")
    ap.add_argument("--max-tareas", type=int, default=3, help="tareas que llegan a `evaluada` (por defecto 3)")
    ap.add_argument("--nivel", choices=["P", "S", "U"], help="nivel objetivo (por defecto rota S, P, U)")
    ap.add_argument("--continuar", nargs="+", metavar="TAREA_ID", help="tramo B / reanudar expedientes")
    ap.add_argument("--revisor", help="quien hizo la revisión humana 1 de los expedientes de --continuar")
    ap.add_argument("--presupuesto-ciclo", type=float, metavar="USD",
                    help="tope adicional para este ciclo (además del 90 %% del tope semanal)")
    ap.add_argument("--estado", action="store_true", help="lista los expedientes y su estado")
    ap.add_argument("--nueva-version", metavar="MEJORAS.json",
                    help="JSON {tarea_id: [{criterio, mejora_minima}]}: v+1 de la tarea; se evalúa y queda "
                         "pendiente de la revisión humana 1")
    ap.add_argument("--rehacer-guia", metavar="OBSERVACIONES.json",
                    help="revisión humana 2: JSON {tarea_id: [observaciones]}; rehace la guía (exige --revisor)")
    ap.add_argument("--aceptar-hallazgos", action="store_true",
                    help="con --continuar y --revisor: el revisor leyó los hallazgos del verificador sobre la tarea "
                         "(marca hallazgos_tarea) y decide seguir igual")
    ap.add_argument("--archivar", nargs="+", metavar="TAREA_ID",
                    help="archivo humano desde cualquier estado no terminal (en borrador/evaluada: revisión humana 1 "
                         "negativa); exige --motivo y --revisor; sin API")
    ap.add_argument("--version-sin-cambios", nargs="+", metavar="TAREA_ID",
                    help="rescate de un falso rechazo: v+1 idéntica que hereda la evaluación (exige --motivo; sin API)")
    ap.add_argument("--hasta-evaluada", action="store_true",
                    help="con --continuar y sin --revisor: reanuda borradores solo hasta `evaluada` (pendiente de la "
                         "revisión humana 1)")
    ap.add_argument("--motivo", help="con --archivar o --version-sin-cambios: motivo que queda en el expediente")
    a = ap.parse_args(argv)

    rutas = Rutas()
    if a.estado:
        for p in sorted(rutas.expedientes.glob("*.json")):
            d = json.loads(p.read_text(encoding="utf-8"))
            m = d.get("marcas", {})
            extra = [x for x in (m.get("pendiente"), "inestable" if m.get("evaluacion_inestable") else None,
                                 "error" if m.get("ultimo_error") else None) if x]
            print(f"{d['tarea_id']}: {d['estado']} (evaluaciones {d['iteraciones']}) {' · '.join(extra)}")
        return 0
    if a.archivar:
        if not (a.motivo and a.revisor):
            ap.error("--archivar exige --motivo y --revisor")
        ciclo = Ciclo(rutas=rutas)   # sin releer la noticia: archivar no agrega texto
        reg = ciclo.archivar(a.archivar, motivo=a.motivo, revisor=a.revisor)
        print(_resumen(reg))
        return 1 if reg["errores"] else 0
    if a.version_sin_cambios:
        if not a.motivo:
            ap.error("--version-sin-cambios exige --motivo")
        ciclo = Ciclo(rutas=rutas, releer_noticia=True)   # relee la noticia: invariante 3 y verificación previa
        reg = ciclo.version_sin_cambios(a.version_sin_cambios, motivo=a.motivo)
        print(_resumen(reg))
        return 1 if reg["errores"] else 0
    if a.hasta_evaluada and not a.continuar:
        ap.error("--hasta-evaluada va con --continuar")
    if a.hasta_evaluada and (a.revisor or a.aceptar_hallazgos):
        ap.error("--hasta-evaluada no marca la revisión humana 1: va sin --revisor ni --aceptar-hallazgos")
    if a.aceptar_hallazgos and not (a.continuar and a.revisor):
        ap.error("--aceptar-hallazgos va con --continuar y --revisor")
    if a.nueva_version:
        mej = json.loads(Path(a.nueva_version).read_text(encoding="utf-8"))
        ciclo = Ciclo(rutas=rutas, presupuesto_ciclo_usd=a.presupuesto_ciclo, releer_noticia=True)
        reg = ciclo.nueva_version(mej)
        print(_resumen(reg))
        return 3 if reg["detenido_por_tope"] else 0
    if a.rehacer_guia:
        if not a.revisor:
            ap.error("--rehacer-guia exige --revisor (revisión humana 2)")
        obs = json.loads(Path(a.rehacer_guia).read_text(encoding="utf-8"))
        ciclo = Ciclo(rutas=rutas, presupuesto_ciclo_usd=a.presupuesto_ciclo, releer_noticia=True)
        reg = ciclo.rehacer_guia(obs, revisor=a.revisor)
        print(_resumen(reg))
        return 3 if reg["detenido_por_tope"] else 0
    if a.revisor and not a.continuar:
        ap.error("--revisor solo se usa con --continuar (la revisión humana 1 es de un expediente ya evaluado)")
    if a.noticia and a.continuar:
        ap.error("--noticia y --continuar son órdenes distintas")
    texto = Path(a.texto_noticia).read_text(encoding="utf-8") if a.texto_noticia else None

    ciclo = Ciclo(rutas=rutas, presupuesto_ciclo_usd=a.presupuesto_ciclo, releer_noticia=True)
    if a.continuar:
        if texto and len(a.continuar) != 1:
            ap.error("--texto-noticia exige un solo id")
        reg = ciclo.continuar(a.continuar, revisor=a.revisor, textos={a.continuar[0]: texto} if texto else None,
                              aceptar_hallazgos=a.aceptar_hallazgos, hasta_evaluada=a.hasta_evaluada)
    else:
        noticias = _leer_noticias(a.noticia) if a.noticia else None
        textos = None
        if texto:
            if not noticias or len(noticias) != 1:
                ap.error("--texto-noticia exige exactamente una noticia")
            textos = {noticias[0]["id"]: texto}
        reg = ciclo.correr(noticias=noticias, max_tareas=a.max_tareas, nivel=a.nivel,
                           filtrar=a.con_filtro if noticias is not None else None, textos=textos)
    print(_resumen(reg))
    return 3 if reg["detenido_por_tope"] else 0


if __name__ == "__main__":
    sys.exit(main())
