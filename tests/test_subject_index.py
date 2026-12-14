import json
import unittest

from tools.build import ROOT, subject_index


class SubjectIndexTests(unittest.TestCase):
    def test_grouped_terms_keep_individual_definitions(self):
        definitions = {
            "def-big-data": {"term": "Big Data"},
            "def-volumen": {"term": "Volumen"},
            "def-atomicidad": {"term": "Atomicidad"},
            "def-aislamiento": {"term": "Aislamiento"},
        }
        index = subject_index("BD", definitions)
        self.assertIn('("Big Data (cinco V)", <def-big-data>)', index)
        self.assertIn('("Transacciones (propiedades ACID)", <def-atomicidad>)', index)
        self.assertNotIn("<def-volumen>", index)
        self.assertNotIn("<def-aislamiento>", index)
        self.assertNotIn("query(heading)", index)
        self.assertEqual(len(definitions), 4)

    def test_empty_selection_omits_index(self):
        self.assertEqual(subject_index("BD", {"def-valor": {"term": "Valor"}}), "")

    def test_selected_anchors_exist(self):
        labels = json.loads((ROOT / "tools/BD.index.json").read_text(encoding="utf-8"))
        notes = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "BD").rglob("*.md"))
        for anchor in labels:
            self.assertIn(f'id="{anchor}"', notes, anchor)
        self.assertEqual(len(labels), len(set(labels.values())))
