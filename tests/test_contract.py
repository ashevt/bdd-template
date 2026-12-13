"""Exercise the shipped command from disposable product copies."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ContractTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        shutil.copytree(ROOT / "scripts", self.root / "scripts")
        shutil.copytree(
            ROOT / "examples/echo",
            self.root,
            dirs_exist_ok=True,
            ignore=shutil.ignore_patterns("__pycache__"),
        )
        self.behavior = self.root / "docs/behavior.md"
        self.feature = self.root / "specs/echo.feature"
        self.lesson = self.root / "lesson.py"

    def check(self, expected, text, *args):
        result = subprocess.run(
            [sys.executable, "scripts/check.py", *args],
            check=False,
            cwd=self.root,
            encoding="utf-8",
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=20,
        )
        self.assertEqual(expected, result.returncode, result.stdout)
        self.assertIn(text, result.stdout)
        return result.stdout

    def edit(self, path, old, new):
        body = path.read_text(encoding="utf-8")
        self.assertIn(old, body)
        path.write_text(body.replace(old, new, 1), encoding="utf-8")

    def test_new_copy_then_first_promise(self):
        self.feature.unlink()
        self.behavior.write_text("# Behavior\n", encoding="utf-8")
        self.check(0, "No product contract yet")
        self.check(1, "Strict mode", "--strict")
        self.behavior.write_text("A1. Open a lesson.\n", encoding="utf-8")
        self.check(0, "NONE")
        self.check(1, "1 unlinked", "--strict")

    def test_rehearse_red_and_green_with_identical_examples(self):
        examples = self.feature.read_bytes()
        self.edit(self.lesson, "2 * metres / 340", "metres / 340")
        output = self.check(1, "Expected 1.0 s, got 0.5", "--strict")
        self.assertIn("PASSED", output)
        self.edit(self.lesson, "metres / 340", "2 * metres / 340")
        self.check(0, "3 clauses, 4 scenarios, 0 unlinked", "--strict")
        self.assertEqual(examples, self.feature.read_bytes())

    def test_duplicate_contract_id(self):
        self.edit(self.behavior, "E2.", "E1.")
        self.check(2, "duplicate clause E1")

    def test_invalid_links_fail_before_bindings_execute(self):
        original = self.feature.read_text(encoding="utf-8")
        self.lesson.write_text("raise RuntimeError('must never run')", encoding="utf-8")
        for tags, reason in [
            ("", "missing scenario tag"),
            ("@covers_X9", "unknown clause"),
            ("@covers_E1 @covers_E1", "duplicate clause tag"),
        ]:
            with self.subTest(tags=tags):
                self.feature.write_text(
                    original.replace("@covers_E1", tags), encoding="utf-8"
                )
                self.check(2, reason)

    def test_multiple_actions_rejected(self):
        self.edit(
            self.feature,
            "Then the reported",
            "When I reopen the lesson\n    Then the reported",
        )
        self.check(2, "one When")

    def test_undefined_step_is_not_coverage(self):
        self.edit(self.feature, "Then the reported", "Then the unseen")
        self.check(1, "UNDEFINED")

    def test_rows_cannot_disappear_silently(self):
        self.edit(self.feature, "      | 0      |\n      | -10    |", "")
        self.check(2, "empty outline")

    def test_skip_does_not_count_as_verified(self):
        self.edit(self.feature, "@covers_E3", "@skip @covers_E3")
        (self.root / "specs/environment.py").write_text(
            "def before_scenario(context, scenario):\n"
            "    if 'skip' in scenario.tags:\n"
            "        scenario.skip('missing access')\n",
            encoding="utf-8",
        )
        self.check(1, "SKIPPED", "--strict")

    def test_unlinked_promise_does_not_hide_passing_scenarios(self):
        with self.behavior.open("a", encoding="utf-8") as stream:
            stream.write("\nE4. Display a hint.\n")
        self.check(0, "4 clauses, 4 scenarios, 1 unlinked")
        self.check(1, "NONE", "--strict")
