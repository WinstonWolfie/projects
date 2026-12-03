import re
import sys
from pathlib import Path


FRONT_MATTER = re.compile(
    rb"\A---[ \t]*\r?\n.*?^(?:---|\.\.\.)[ \t]*(?:\r?\n|$)",
    re.MULTILINE | re.DOTALL,
)
END_RAW = re.compile(rb"\{%-?\s*endraw\s*-?%\}")


def protect_note(content: bytes) -> bytes:
    front_matter = FRONT_MATTER.match(content)
    split = front_matter.end() if front_matter else 0
    header, body = content[:split], content[split:]
    if header and not header.endswith(b"\n"):
        header += b"\n"
    body = END_RAW.sub(
        lambda match: b"{% endraw %}{{ '" + match.group() + b"' }}{% raw %}",
        body,
    )
    return header + b"{% raw %}" + body + b"{% endraw %}"


def prepare_notes(root: Path) -> int:
    count = 0
    for path in root.rglob("*.md"):
        relative = path.relative_to(root)
        if len(relative.parts) < 2 or any(
            part.startswith((".", "_")) for part in relative.parts[:-1]
        ):
            continue
        path.write_bytes(protect_note(path.read_bytes()))
        count += 1
    return count


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        raise SystemExit("Usage: python prepare_notes.py BUILD_SOURCE_DIRECTORY")
    print(f"Protected {prepare_notes(Path(sys.argv[1]))} Markdown notes.")
