"""Portable package smoke tests using only the Python standard library."""
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "ui-polish-kit"
PACKAGE = ROOT / "skills" / NAME


def files(folder):
    return {p.relative_to(folder):p.read_bytes() for p in folder.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts}


class Distribution(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)

    def install(self, *args, env=None, success=True):
        run = subprocess.run([sys.executable, str(ROOT / "install.py"), *args],
                             capture_output=True, text=True, env=env)
        self.assertEqual(run.returncode == 0, success, run.stderr)

    def test_replica(self):
        self.install("--project", self.project)
        for client in [".agents",".claude"]:
            dest = self.project / client / "skills" / NAME
            self.assertEqual(files(PACKAGE), files(dest))

    def test_preserve_existing(self):
        claude = self.project / ".claude" / "skills" / NAME
        claude.mkdir(parents=True)
        existing = claude / "SKILL.md"
        existing.write_text("custom")
        self.install("--project", self.project, success=False)
        self.assertEqual(existing.read_text(), "custom")
        self.assertFalse((self.project / ".agents").exists())

    def test_custom_home(self):
        codex = self.project / "user codex"
        claude = self.project / "user claude"
        env = {**os.environ, "CODEX_HOME": str(codex), "CLAUDE_CONFIG_DIR": str(claude)}
        self.install("--user", "--client", "claude", env=env)
        self.assertFalse(codex.exists())
        self.assertEqual(files(PACKAGE), files(claude / "skills" / NAME))

    def test_symlink(self):
        other = self.project / "other"
        other.mkdir()
        repo = self.project / "repo"
        repo.mkdir()
        try:
            (repo / ".agents").symlink_to(other, target_is_directory=True)
        except OSError:
            self.skipTest("Symlinks unavailable")
        self.install("--project", repo, success=False)
        self.assertEqual(list(other.iterdir()), [])

    def test_docs(self):
        for doc in ROOT.rglob("*.md"):
            if ".git" in doc.parts:
                continue
            text = doc.read_text(encoding="utf-8")
            for path in re.findall(r'\]\(([^)]+)\)|<img src="([^"]+)"', text):
                target = next(p for p in path if p)
                if "://" not in target:
                    resolved = (doc.parent / target.split("#")[0]).resolve()
                    self.assertTrue(resolved.exists(), (doc, target))
                    if PACKAGE in doc.parents:
                        self.assertTrue(resolved.is_relative_to(PACKAGE), target)


if __name__ == "__main__":
    unittest.main()
