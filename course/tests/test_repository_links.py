"""Every relative link and figure in the course Markdown must point at a file.

Run from the repository root with python -m unittest discover -s course/tests.
"""
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r'!?\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
SKIP = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|#)", re.I)
# Pages that show link syntax as an example rather than linking anywhere.
EXAMPLES_ONLY = {"course/chapter_recipe.md"}


def tracked_markdown() -> list[Path]:
    listed = subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True, check=False)
    names = listed.stdout.split("\n") if listed.returncode == 0 else []
    paths = [ROOT / name for name in names if name] or sorted(ROOT.rglob("*.md"))
    # audit/ and the dated reviews are records of an earlier state; their links are not maintained.
    return [p for p in paths if p.exists() and ".git" not in p.parts and "audit" not in p.parts
            and not p.name.startswith("DECODING_AI_COMBINED_REVIEW")]


class RepositoryLinks(unittest.TestCase):
    def test_relative_links_resolve(self):
        broken = []
        for path in tracked_markdown():
            rel = path.relative_to(ROOT).as_posix()
            if rel in EXAMPLES_ONLY:
                continue
            text = re.sub(r"(?s)```.*?```|~~~.*?~~~", "", path.read_text(encoding="utf-8"))
            text = re.sub(r"`[^`\n]*`", "", text)
            for target in LINK.findall(text):
                if SKIP.match(target):
                    continue
                file_part = target.split("#", 1)[0]
                if file_part and not (path.parent / file_part).exists():
                    broken.append(f"{rel} -> {target}")
        self.assertEqual(broken, [], "broken relative links:\n" + "\n".join(broken))


if __name__ == "__main__":
    unittest.main()
