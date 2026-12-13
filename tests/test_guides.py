"""Keep the navigation available in a plain copy, even without Git."""

import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class GuideTests(unittest.TestCase):
    def test_links_in_guides_resolve(self):
        guides = [ROOT / "AGENTS.md", ROOT / "CLAUDE.md", ROOT / "README.md"]
        for folder in [
            "docs",
            "specs",
            ".agents/skills",
            "examples",
            "control_center",
            "records",
        ]:
            guides.extend((ROOT / folder).rglob("AGENTS.md"))
        guides.extend((ROOT / ".agents/skills").glob("*/SKILL.md"))
        for guide in guides:
            for link in re.findall(
                r"\]\(([^ )]+)\)", guide.read_text(encoding="utf-8")
            ):
                url = urlsplit(link)
                if url.scheme or not url.path:
                    continue
                target = (guide.parent / unquote(url.path)).resolve()
                with self.subTest(guide=guide.relative_to(ROOT), link=link):
                    self.assertTrue(target.is_relative_to(ROOT) and target.exists())

    def test_skills_are_discoverable(self):
        folder = ROOT / ".agents/skills"
        guide = (folder / "AGENTS.md").read_text(encoding="utf-8")
        skills = list(folder.glob("*/SKILL.md"))
        self.assertTrue(skills)
        for path in skills:
            with self.subTest(skill=path.parent.name):
                self.assertIn(path.relative_to(folder).as_posix(), guide)
                text = path.read_text(encoding="utf-8")
                name = re.escape(path.parent.name)
                self.assertRegex(
                    text, rf"\A---\nname: {name}\ndescription: [^\n]+\n---\n"
                )
