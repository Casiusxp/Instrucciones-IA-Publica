"""Pruebas de comprobar.py sobre una copia temporal de la biblioteca."""
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = RAIZ / "scripts" / "comprobar.py"
RELEVO = "plantillas/claude-skills/.claude/skills/relevo/SKILL.md"


class ComprobarTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.copia = pathlib.Path(tmp.name) / "biblioteca"
        shutil.copytree(RAIZ, self.copia, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def ejecutar(self):
        return subprocess.run([sys.executable, "-B", str(SCRIPT), str(self.copia)],
                              capture_output=True, text=True)

    def cambiar(self, ruta, antes, despues):
        fichero = self.copia / ruta
        texto = fichero.read_text(encoding="utf-8")
        self.assertIn(antes, texto)
        fichero.write_text(texto.replace(antes, despues, 1), encoding="utf-8")

    def anadir(self, ruta, linea):
        with (self.copia / ruta).open("a", encoding="utf-8") as fichero:
            fichero.write("\n" + linea + "\n")

    def assertFalla(self, fragmento):
        resultado = self.ejecutar()
        self.assertEqual(resultado.returncode, 1, resultado.stdout + resultado.stderr)
        self.assertIn(fragmento, resultado.stdout)

    def test_la_biblioteca_actual_pasa(self):
        resultado = self.ejecutar()
        self.assertEqual(resultado.returncode, 0, resultado.stdout + resultado.stderr)

    def test_enlace_a_archivo_inexistente(self):
        self.anadir("README.md", "[roto](guias/no-existe.md)")
        self.assertFalla("guias/no-existe.md")

    def test_ancla_inexistente(self):
        self.anadir("README.md", "[roto](guias/eficiencia.md#no-existe)")
        self.assertFalla("#no-existe")

    def test_url_propia_de_main_a_archivo_inexistente(self):
        self.anadir("README.md", "[roto](https://github.com/Casiusxp/efficient-ai-workflows/blob/main/no.md)")
        self.assertFalla("blob/main/no.md")

    def test_la_excepcion_solo_vale_en_su_archivo(self):
        self.anadir("README.md", "![diagrama](ROADMAP.png)")
        self.assertFalla("README.md")

    def test_plantilla_divergente(self):
        self.cambiar("plantillas/proyecto/AGENTS.template.md", "never force push", "force push allowed")
        self.assertFalla("AGENTS.template.md no coincide")

    def test_checkpoint_de_relevo_divergente(self):
        self.cambiar(RELEVO, "4. Tests and evidence:", "4. Validation:")
        self.assertFalla("Tests and evidence")

    def test_bloque_de_relevo_de_la_skill_divergente_del_canonico(self):
        self.cambiar("guias/relevo.md", "Emisor: IA y rol", "Autor: IA y rol")
        self.assertFalla("IA-RELEVO")

    def test_skill_de_relevo_sin_el_bloque(self):
        self.cambiar(RELEVO, "IA-RELEVO v1\nIssue/PR", "OTRO v1\nIssue/PR")
        self.assertFalla("IA-RELEVO")

    def test_falta_una_ruta_publicada(self):
        (self.copia / "guias/protocolo-multi-ia.md").unlink()
        self.assertFalla("ruta publicada ausente: guias/protocolo-multi-ia.md")

    def test_ruta_del_indice_demasiado_grande(self):
        self.anadir("guias/verificacion.md", "relleno " * 1500)
        self.assertFalla("carga más de 3000 tokens")

    def test_prompt_que_no_exige_agents_local(self):
        self.cambiar("prompts/ingenieria.md", "Requires a self-contained local AGENTS.md; if missing, stop and apply P01 first.\n", "")
        self.assertFalla("P07 no exige AGENTS.md local")

    def test_prompt_sin_barreras(self):
        self.cambiar("prompts/entrega.md", "never force-push", "force-push allowed")
        self.assertFalla("P15 sin las barreras")

    def test_prompt_operativo_ausente(self):
        self.cambiar("prompts/ingenieria.md", "## P07.", "## P99.")
        self.assertFalla("IDs operativos ausentes, repetidos o inesperados")

    def test_plantilla_antigua_divergente(self):
        self.anadir("plantillas/TODO.md", "otra cosa")
        self.assertFalla("plantillas/TODO.md no coincide")

    def test_plantilla_antigua_convertida_en_redireccion(self):
        (self.copia / "plantillas/AGENTS.md").write_text("<!-- redirección -->\n# Movido\n", encoding="utf-8")
        self.assertFalla("plantillas/AGENTS.md no coincide")

    def test_datos_de_coordinacion_divergentes(self):
        self.cambiar("plantillas/CONTINUIDAD_MULTI_IA.md", "Fuente de verdad:", "Origen:")
        self.assertFalla("CONTINUIDAD_MULTI_IA.md")

    def test_enlace_interno_a_redireccion(self):
        self.anadir("README.md", "[viejo](guias/markitdown.md)")
        self.assertFalla("enlaza a una redirección")

    def test_ancla_publicada_perdida(self):
        self.cambiar("guias/protocolo-multi-ia.md", "## Automatizaciones seguras", "## Otra cosa")
        self.assertFalla("ancla publicada ausente: guias/protocolo-multi-ia.md#automatizaciones-seguras")

    def test_falta_un_canonico_sin_traceback(self):
        for ruta in ("AGENTS.md", "README.md", "guias/relevo.md", "plantillas/proyecto/AGENTS.template.md",
                     "plantillas/proyecto/PROJECT_STATE.md", RELEVO):
            with self.subTest(ruta=ruta):
                fichero = self.copia / ruta
                original = fichero.read_bytes()
                fichero.unlink()
                resultado = self.ejecutar()
                fichero.write_bytes(original)
                self.assertEqual(resultado.returncode, 1)
                self.assertNotIn("Traceback", resultado.stderr)
                self.assertIn(f"ERROR falta el archivo canónico {ruta}", resultado.stdout)

    def test_agents_supera_el_limite(self):
        relleno = "relleno " * 50  # ~100 tokens: el límite debe quedar ajustado
        self.anadir("AGENTS.md", relleno)
        self.anadir("plantillas/proyecto/AGENTS.template.md", relleno)
        self.assertFalla("supera el límite")


if __name__ == "__main__":
    unittest.main()
