from pathlib import Path
import re
import sqlite3
import unittest

from tools.build import ROOT, ra_files


class StoreExample(unittest.TestCase):
    def test_scripts_are_not_chapters(self):
        for name in ("schema.sql", "datos.sql"):
            self.assertEqual(ra_files(Path(name)), [])

    def test_reference_tables_match_mysql_seed(self):
        nf = next((ROOT / "BD").glob("NF2 *"))
        schema = (nf / "schema.sql").read_text(encoding="utf-8")
        seed = (nf / "datos.sql").read_text(encoding="utf-8")
        note = (nf / "0.2 - Datos.md").read_text(encoding="utf-8")
        tables = re.findall(r"CREATE TABLE (\w+) \((.*?)\n\) ENGINE", schema, re.S)
        self.assertEqual(len(tables), 5)
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        for table, ddl in tables:
            with self.subTest(table=table):
                columns = re.findall(r"^    (\w+) (?:INT|VARCHAR|DECIMAL|DATE)", ddl, re.M)
                block = note.split(f"**{table}**\n\n")[1].split("\n\n")[0]
                rows = [[v.strip() for v in line.strip("|").split("|")]
                        for line in block.splitlines()]
                self.assertEqual(rows[0], columns)
                values = seed.split(f"INSERT INTO {table} VALUES")[1].split(";")[0]
                # Parse only the literal rows. MySQL handles the DDL and constraints.
                data = db.execute("VALUES " + values).fetchall()
                expected = [["NULL" if v is None else f"{v:.2f}" if isinstance(v, float)
                             else str(v) for v in row] for row in data]
                self.assertEqual(rows[2:], expected)
