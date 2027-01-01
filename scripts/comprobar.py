#!/usr/bin/env python3
"""Comprueba enlaces internos, sincronización de copias, rutas publicadas y tamaño.

Uso: python3 scripts/comprobar.py [raíz]
Solo lee archivos; no usa la red. Sale con 1 si encuentra errores.
"""
import os
import pathlib
import re
import sys

PROPIO = "https://github.com/Casiusxp/efficient-ai-workflows/blob/main/"
PLANTILLA_RELEVO = "plantillas/claude-skills/.claude/skills/relevo/SKILL.md"

# Rutas que solo existen en el proyecto de destino.
EXCEPCIONES = {
    ("plantillas/proyecto/ROADMAP.md", "ROADMAP.png"),
    ("plantillas/ROADMAP.md", "ROADMAP.png"),
    (PLANTILLA_RELEVO, "docs/history/checkpoints.md"),
}

# Tokens estimados (caracteres/4). Margen mínimo: si se añade una regla, recortar otra.
# Subidos 100 por las reglas de reserva sin permiso o caducada.
LIMITES = {"AGENTS.md": 1200, "plantillas/proyecto/AGENTS.template.md": 1300}
LIMITE_RUTA = 3000  # suma de lo que enlaza una fila del índice del README

# Rutas enlazadas desde proyectos ya creados: deben seguir resolviendo (contenido o redirección).
PUBLICADAS = """
AGENTS.md README.md
guias/arquitectura-diseno.md guias/consultas-web.md guias/continuidad.md guias/eficiencia.md
guias/herramientas-recomendadas.md guias/herramientas.md guias/markitdown.md
guias/protocolo-multi-ia.md guias/relevo.md guias/verificacion.md
plantillas/AGENTS.md plantillas/CONTINUIDAD_MULTI_IA.md plantillas/DECISIONS.md plantillas/PROJECT_MAP.md
plantillas/PROJECT_STATE.md plantillas/ROADMAP.md plantillas/TODO.md plantillas/copilot-instructions.md
plantillas/claude-skills/README.md plantillas/claude-skills/.claude/skills/auditar/SKILL.md
plantillas/claude-skills/.claude/skills/relevo/SKILL.md plantillas/claude-skills/.claude/skills/retomar/SKILL.md
plantillas/claude-skills/.claude/skills/validar/SKILL.md
prompts/continuidad.md prompts/entrega.md prompts/ingenieria.md prompts/tareas-generales.md
""".split()


ANCLAS = "scripts/anclas_publicadas.txt"
REDIRECCION = "<!-- redirección -->"

# Sin ellos no se puede comprobar nada.
CANONICOS = ["AGENTS.md", "README.md", "guias/relevo.md", "plantillas/proyecto/AGENTS.template.md",
             "plantillas/proyecto/PROJECT_STATE.md", PLANTILLA_RELEVO]

# Ruta antigua copiable -> canónica. Deben ser idénticas para funcionar copiadas sin la biblioteca.
COPIAS = {f"plantillas/{n}.md": f"plantillas/proyecto/{n}.md"
          for n in ("PROJECT_STATE", "PROJECT_MAP", "TODO", "DECISIONS", "ROADMAP")}
COPIAS["plantillas/AGENTS.md"] = "plantillas/proyecto/AGENTS.template.md"
COPIAS["plantillas/copilot-instructions.md"] = "plantillas/adaptadores/copilot-instructions.md"

# Cada prompt se copia suelto.
EXIGE_AGENTS = "Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first."
BARRERAS = ("Without explicit owner authorization, do not merge, publish, spend, or trigger or rerun "
            "Actions (including via push or PR); never force-push. Do not expose secrets or personal data; "
            "test with fictitious data.")
CON_BARRERAS = {"P01", "P05", "P07", "P10", "P12", "P15", "P16", "P17", "P20", "P21", "P25"}


def leer_markdown(raiz):
    textos = {}
    for carpeta, subcarpetas, ficheros in os.walk(raiz):
        subcarpetas[:] = [s for s in subcarpetas if s != ".git"]
        for nombre in ficheros:
            if nombre.endswith(".md"):
                ruta = pathlib.Path(carpeta, nombre)
                textos[ruta.relative_to(raiz).as_posix()] = ruta.read_text(encoding="utf-8")
    return textos


def anclas(texto):
    sin_codigo = re.sub(r"^(```|~~~).*?^\1", "", texto, flags=re.M | re.S)
    titulos = re.findall(r"^#+\s+(.*)$", sin_codigo, re.M)
    explicitas = set(re.findall(r'<a id="([^"]+)"', sin_codigo))
    return explicitas | {re.sub(r"[^\w\- ]", "", t.strip().lower()).replace(" ", "-") for t in titulos}


def comprobar_enlaces(raiz, textos):
    errores = []
    for origen, texto in textos.items():
        for numero, linea in enumerate(texto.split("\n"), 1):
            for url in re.findall(r"\]\(([^)\s]+)\)", linea):
                propio = url.startswith(PROPIO)
                if not propio and re.match(r"[a-z]+:", url):
                    continue
                destino, _, ancla = url.removeprefix(PROPIO).partition("#")
                if (origen, destino) in EXCEPCIONES:
                    continue
                if destino:
                    base = "" if propio else os.path.dirname(origen)
                    destino = os.path.normpath(os.path.join(base, destino))
                else:
                    destino = origen
                if not (raiz / destino).exists():
                    errores.append(f"{origen}:{numero}: enlace roto {url}")
                elif ancla and destino in textos and ancla not in anclas(textos[destino]):
                    errores.append(f"{origen}:{numero}: ancla inexistente {url}")
                elif textos.get(destino, "").startswith(REDIRECCION) and not texto.startswith(REDIRECCION):
                    errores.append(f"{origen}:{numero}: enlaza a una redirección {url}")
    return errores


def reglas(texto):
    """Cuerpo común de AGENTS.md y su copia, sin las diferencias admitidas."""
    inicio = texto.find("Apply these rules")
    cuerpo = texto[max(inicio, 0):].replace(PROPIO, "")
    return cuerpo.strip()


def comprobar_copias(textos):
    errores = []
    if reglas(textos["AGENTS.md"]) != reglas(textos["plantillas/proyecto/AGENTS.template.md"]):
        errores.append("plantillas/proyecto/AGENTS.template.md no coincide con AGENTS.md")
    estado = textos["plantillas/proyecto/PROJECT_STATE.md"]
    seccion = re.search(r"^(## [^\n]*checkpoint[^\n]*)$\n(.*?)(?=^## |\Z)", estado, re.M | re.S | re.I)
    if not seccion:
        return errores + ["plantillas/proyecto/PROJECT_STATE.md: falta la sección de checkpoint"]
    esperado = [seccion[1]] + re.findall(r"^\d\. [^:\n]+:", seccion[2], re.M)
    for fragmento in esperado:
        if fragmento not in textos[PLANTILLA_RELEVO]:
            errores.append(f"{PLANTILLA_RELEVO}: falta «{fragmento}» de la plantilla de estado")
    return errores


def bloque_relevo(texto):
    hallado = re.search(r"^```text\n(IA-RELEVO v1\n.*?)^```", texto, re.M | re.S)
    return hallado[1] if hallado else None


def comprobar_relevo(textos):
    canonico = bloque_relevo(textos["guias/relevo.md"])
    if canonico is None:
        return ["guias/relevo.md: falta el bloque IA-RELEVO v1"]
    if bloque_relevo(textos[PLANTILLA_RELEVO]) != canonico:
        return [f"{PLANTILLA_RELEVO}: el bloque IA-RELEVO v1 no coincide con guias/relevo.md"]
    return []


def comprobar_antiguas(textos):
    errores = [f"{vieja} no coincide con {nueva}" for vieja, nueva in COPIAS.items()
               if textos.get(vieja) is None or textos.get(vieja) != textos.get(nueva)]
    patron = r"^```text\n(Fuente de verdad:.*?)^```"
    canonico = re.search(patron, textos["guias/relevo.md"], re.M | re.S)
    copia = re.search(patron, textos.get("plantillas/CONTINUIDAD_MULTI_IA.md", ""), re.M | re.S)
    if not canonico or not copia or canonico[1] != copia[1]:
        errores.append("plantillas/CONTINUIDAD_MULTI_IA.md: datos de coordinación distintos de guias/relevo.md")
    return errores


def comprobar_prompts(textos):
    errores = []
    vistos = []
    for ruta, texto in textos.items():
        if not ruta.startswith("prompts/"):
            continue
        for ident, cuerpo in re.findall(r"^## (P\d\d)\..*?~~~text\n(.*?)~~~", texto, re.M | re.S):
            vistos.append(ident)
            if ident != "P01" and EXIGE_AGENTS not in cuerpo:
                errores.append(f"{ruta}: {ident} no exige AGENTS.md local ni P01")
            if ident in CON_BARRERAS and BARRERAS not in cuerpo:
                errores.append(f"{ruta}: {ident} sin las barreras de seguridad y autorización")
    esperados = {f"P{i:02d}" for i in range(1, 27)} - {"P03"}  # alias de P02
    if set(vistos) != esperados or len(vistos) != len(esperados):
        errores.append("prompts: IDs operativos ausentes, repetidos o inesperados")
    return errores


def comprobar_anclas(raiz, textos):
    if not (raiz / ANCLAS).exists():
        return [f"falta el archivo canónico {ANCLAS}"]
    errores = []
    for linea in (raiz / ANCLAS).read_text(encoding="utf-8").splitlines():
        if linea and not linea.startswith("# "):
            ruta, _, ancla = linea.partition("#")
            if ancla not in anclas(textos.get(ruta, "")):
                errores.append(f"ancla publicada ausente: {linea}")
    return errores


def tokens(texto):
    """Estimación (caracteres/4), no un recuento real de ningún modelo."""
    return len(texto) // 4


def comprobar_rutas(raiz, textos):
    errores = [f"ruta publicada ausente: {ruta}" for ruta in PUBLICADAS if not (raiz / ruta).exists()]
    for fila in re.findall(r"^\|.*$", textos.get("README.md", ""), re.M):
        destinos = [d for d in re.findall(r"\]\(([^)#\s]+)", fila) if d in textos]
        total = sum(tokens(textos[d]) for d in destinos)
        if total > LIMITE_RUTA:
            errores.append(f"la fila del índice {' + '.join(destinos)} carga más de {LIMITE_RUTA} tokens ({total})")
    return errores


def main():
    raiz = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parent.parent).resolve()
    textos = leer_markdown(raiz)
    faltan = [f"falta el archivo canónico {ruta}" for ruta in CANONICOS if ruta not in textos]
    if faltan:
        for error in faltan:
            print("ERROR", error)
        print(f"{len(faltan)} errores")
        return 1
    errores = (comprobar_enlaces(raiz, textos) + comprobar_copias(textos) + comprobar_relevo(textos)
               + comprobar_rutas(raiz, textos) + comprobar_antiguas(textos) + comprobar_prompts(textos)
               + comprobar_anclas(raiz, textos))
    for ruta, limite in LIMITES.items():
        print(f"{ruta}: ~{tokens(textos[ruta])} tokens estimados (límite {limite})")
        if tokens(textos[ruta]) > limite:
            errores.append(f"{ruta} supera el límite de {limite} tokens")
    print(f"Total: {len(textos)} documentos, ~{sum(map(tokens, textos.values()))} tokens")
    for error in errores:
        print("ERROR", error)
    print(f"{len(errores)} errores")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
