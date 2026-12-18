from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import unittest

from tools.build import NoteIndex, ROOT, build_module, has_notes, pending_titles, ra_files, render_figures


class FigureTests(unittest.TestCase):
    def test_svg_is_resolved_relative_to_note(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "figuras" / "pedido.svg"
            source.parent.mkdir()
            source.write_text("<svg/>", encoding="utf-8")
            with patch("tools.build.BUILD", root / "build"):
                result = render_figures("![](figuras/pedido.svg)", root / "2.1.md")
            self.assertRegex(result, r"^!\[\]\(diagrams/[a-f0-9]{12}\.svg\)$")
            self.assertEqual((root / "build" / result[4:-1]).read_bytes(), source.read_bytes())


    def test_shared_figure_and_source_only_data(self):
        with TemporaryDirectory() as temp:
            with patch("tools.build.BUILD", Path(temp)):
                md = build_module("BD", False).read_text(encoding="utf-8")
            self.assertNotIn("# Datos iniciales de la tienda", md)
            self.assertNotIn("0.2 - Datos.md", md)
            self.assertNotIn("pedido101.svg", md)
            self.assertIn("*Figura 2.*", md)
            self.assertLess(md.index("## 1.2."), md.index("*Figura 2.*"))


class ChapterContent(unittest.TestCase):
    def test_folder_topic_is_at_the_same_level_as_its_siblings(self):
        with TemporaryDirectory() as temp:
            ra = Path(temp)
            folder = ra / "4.4 - Control de versiones"
            folder.mkdir()
            topic = folder / (folder.name + ".md")
            child = folder / "4.4.1 - Repositorios remotos.md"
            sibling = ra / "4.3 - Git.md"
            for path in (topic, child, sibling):
                path.touch()
            self.assertEqual(ra_files(ra), [(sibling, 1), (topic, 1), (child, 2)])

    def test_skip_placeholder_chapter_with_or_without_tasks(self):
        self.assertFalse(has_notes(["# RA1", "## Tema\n- [ ] TODO: Completar."]))
        self.assertFalse(has_notes(["# RA1\nTODO(tiago): Revisar."]))
        self.assertFalse(has_notes(["# RA1", "## Tema"]))

    def test_pending_titles_list_ra_and_topics(self):
        chapter = ["# RA4 - Optimización\n- [ ] TODO: Completar.",
                   "## 4.3 Control de versiones.\n- [ ] TODO: Completar.",
                   "### 4.4 Repositorio.\n- [ ] TODO: Completar.",
                   "### 4.4.1 Repositorios remotos.\n- [ ] TODO: Completar."]
        self.assertEqual(pending_titles(chapter),
                         ("RA4 - Optimización", ["4.3 Control de versiones.", "4.4 Repositorio."]))

    def test_keep_partially_written_chapter(self):
        self.assertTrue(has_notes(["# RA1\nTODO: Resumen.", "## Tema\nTexto."]))
        self.assertTrue(has_notes(["# RA1\n## Tema\n| A | B |"]))


class NoteRules(unittest.TestCase):
    def setUp(self):
        self.index = NoteIndex()
        self.path = ROOT / 'BD/NF1/RA1/1.1 - Archivos.md'
        self.note = '<a id="def-registro"></a>**Registro**'
        self.link = '[registro](<1.1 - Archivos.md#def-registro>)'

    def test_source_location_and_forward_reference(self):
        self.index.scan(self.path.with_name('1.2.md'), self.link)
        self.index.scan(self.path, '# 1.1. Archivos\n\n' + self.note)
        self.index.validate()
        self.assertEqual(self.index.definitions['def-registro'], {
            'term': 'Registro', 'line': 3, 'path': 'BD/NF1/RA1/1.1 - Archivos.md'
        })

    def test_duplicate_anchor_or_term(self):
        self.index.scan(self.path, self.note)
        for note in (self.note.replace('Registro', 'Otro'),
                     self.note.replace('def-registro', 'def-otro').lower()):
            with self.assertRaisesRegex(ValueError, 'duplicada'):
                self.index.scan(self.path, note)

    def test_wrong_file_or_missing_anchor(self):
        for link in (self.link.replace('1.1', '1.2'), self.link.replace('def-registro', 'def-x')):
            index = NoteIndex()
            index.scan(self.path, self.note + '\n' + link)
            with self.assertRaisesRegex(ValueError, 'destino incorrecto'):
                index.validate()

    def test_repeated_reference_in_same_topic(self):
        with self.assertRaisesRegex(ValueError, 'repetido'):
            self.index.scan(self.path, self.link + '\n' + self.link)

    def test_link_once_per_topic_in_single_file(self):
        path = ROOT / 'DASP/NF1/RA1.md'
        link = '[registro](#def-registro)'
        self.index.scan(path, f'{self.note}\n## 1.2 Datos\n{link}\n## 1.3 Datos\n{link}')
        self.index.validate()

    def test_editorial_rules(self):
        for line in ('## Idea clave', '### Explicación', '## Índice', '## Tabla de contenidos',
                     '## Ejercicios', '### Práctica', '## Respuestas', '<details>',
                     '[Pedidos](<RA1 - Datos.md>)', '<a id="def-x"></a>texto', '```', '~~~sql'):
            with self.subTest(line=line), self.assertRaises(ValueError):
                self.index.scan(self.path, line)

    def test_examples_are_not_prose(self):
        self.index.scan(self.path, f'```markdown\n## Práctica\n{self.note}\n```\n`<details>`')
        self.assertEqual(self.index.definitions, {})


if __name__ == '__main__':
    unittest.main()
