import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.build import cover_metadata


class CoverTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        root = patch("tools.build.ROOT", self.root)
        root.start()
        self.addCleanup(root.stop)
        self.events = self.root / "VERSION"
        self.events.touch()
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.org")
        self.commit("ED/a.md", "ED/b.md", "BD/a.md")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def commit(self, *paths):
        for name in paths:
            path = self.root / name
            path.parent.mkdir(exist_ok=True)
            path.touch()
        self.git("add", ".")
        self.git("commit", "-qm", "test")
        return self.git("rev-parse", "HEAD")

    def event(self, kind):
        with self.events.open("a") as out:
            out.write(f"BD {kind} {self.git('rev-parse', 'HEAD')} 2026-12-17\n")
        self.commit("VERSION")

    def test_module_history(self):
        self.commit("tools/build.py")
        self.commit("tools/BD.index.json")
        self.assertEqual(cover_metadata("ED")[0], "0.0.1")
        self.assertEqual(cover_metadata("BD")[0], "0.0.2")
        (self.root / "ED/new.md").touch()
        self.assertEqual(cover_metadata("ED")[0], "0.0.1 (borrador)")
        self.assertEqual(cover_metadata("BD")[0], "0.0.2")

    def test_release_and_explicit_completion(self):
        self.event("release")
        self.assertEqual(cover_metadata("BD"), ("0.1.0", "17 de diciembre de 2026"))
        self.commit("BD/b.md")
        self.assertEqual(cover_metadata("BD")[0], "0.1.1")
        self.event("release")
        self.assertEqual(cover_metadata("BD")[0], "0.2.0")
        self.commit("BD/c.md")
        self.event("complete")
        self.assertEqual(cover_metadata("BD")[0], "1.0.0")
        self.commit("BD/d.md")
        self.assertEqual(cover_metadata("BD")[0], "1.0.1")
        self.event("release")
        self.assertEqual(cover_metadata("BD")[0], "1.1.0")
        self.assertEqual(cover_metadata("ED")[0], "0.0.1")

    def test_missing_history(self):
        self.event("release")
        with patch("tools.build.shutil.which", return_value=None):
            self.assertEqual(cover_metadata("BD"), ("0.1.0 (sin historial)", "17 de diciembre de 2026"))
            self.assertEqual(cover_metadata("ED")[0], "0.0.0 (sin historial)")

    def test_repeatable_cover(self):
        with patch.dict(os.environ, {"TZ": "Pacific/Kiritimati",
                                     "GIT_COMMITTER_DATE": "2026-01-01T00:01:00+14:00"}):
            self.commit("ED/c.md")
            expected = ("0.0.2", "1 de enero de 2026")
            self.assertEqual(cover_metadata("ED"), expected)
        self.git("config", "log.showSignature", "true")
        self.git("config", "status.showUntrackedFiles", "no")
        self.git("tag", "v1.0.0")
        with patch.dict(os.environ, {"TZ": "America/Los_Angeles"}):
            self.assertEqual(cover_metadata("ED"), expected)
            self.commit("BD/c.md")
            self.assertEqual(cover_metadata("ED"), expected)
            (self.root / "ED/new.md").touch()
            self.assertEqual(cover_metadata("ED")[0], "0.0.2 (borrador)")
