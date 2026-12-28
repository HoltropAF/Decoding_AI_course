"""Write the pages of docs/wiki into a checkout of the GitHub wiki.

    python docs/wiki_tools/publish.py ../Decoding_AI_course.wiki

The pages are copied as they are. Only the pictures change: they come from this repository, each
asked for by the commit that last changed it. By branch name, GitHub and browsers keep showing an
old copy after a picture has changed.
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
PAGES = ROOT / "docs" / "wiki"
SITE = "https://github.com/HoltropAF/Decoding_AI_course"
PICTURE = re.compile(r'(src="|\]\()((?:images|\.\./img|\.\./\.\./figures)/[^")\s]+)')


def online(match: re.Match) -> str:
    file = (PAGES / match[2]).resolve()
    if not file.is_file():
        sys.exit(f"This picture is not there: {match[2]}")
    name = file.relative_to(ROOT).as_posix()
    commit = subprocess.run(["git", "log", "-1", "--format=%H", "--", name], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    return f"{match[1]}{SITE}/raw/{commit or 'main'}/{name}"


def main() -> None:
    if len(sys.argv) != 2 or not (Path(sys.argv[1]) / ".git").exists():
        sys.exit("Give the folder of a checkout of the wiki.")
    pages = sorted(PAGES.glob("*.md"))
    for page in pages:
        text = PICTURE.sub(online, page.read_text(encoding="utf-8"))
        (Path(sys.argv[1]) / page.name).write_text(text, encoding="utf-8")
    print(f"{len(pages)} pages written")


if __name__ == "__main__":
    main()
