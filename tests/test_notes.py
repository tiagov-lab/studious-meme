import unittest

from tools.build import NoteIndex, ROOT, has_notes


class ChapterContent(unittest.TestCase):
    def test_skip_placeholder_chapter_with_or_without_tasks(self):
        self.assertFalse(has_notes(["# RA1", "## Tema\n- [ ] TODO: Completar."]))
        self.assertFalse(has_notes(["# RA1\nTODO(tiago): Revisar."]))
        self.assertFalse(has_notes(["# RA1", "## Tema"]))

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
