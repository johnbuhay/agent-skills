"""Validate relative Markdown links inside a portable skill tree."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


def link_problems(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    for path in sorted(root.rglob("*.md")):
        fence = ""
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            marker = re.match(r"^\s*(`{3,}|~{3,})", line)
            if marker:
                if not fence:
                    fence = marker[1]
                elif line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                    fence = ""
                continue
            if fence:
                continue
            text = re.sub(r"`[^`]*`", "", line)
            for match in re.finditer(r'\[[^\]]*\](?:\(\s*|:\s+)(<[^>]*>|[^)\s]+)', text):
                url = urlsplit(match[1].strip("<>"))
                if url.scheme or url.netloc or not url.path:
                    continue
                target = (path.parent / unquote(url.path)).resolve()
                if not target.is_relative_to(root) or not target.exists():
                    errors.append(f"{path.relative_to(root)}:{number}: missing linked file: {url.path}")
    return errors


if __name__ == "__main__":
    errors = [error for root in sys.argv[1:] for error in link_problems(Path(root))]
    if errors:
        sys.exit("\n".join(errors))
