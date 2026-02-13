from pathlib import Path
import re

# Matches: @Command=0x00#010
MACRO_RE = re.compile(
    r"@(?P<name>\w+)=(?P<body>[^#]+)#010"
)

def load_macros(path: Path) -> dict[str, str]:
    macros: dict[str, str] = {}

    for line in path.read_text().splitlines():
        line = line.strip()
        if not line.startswith("@"):
            continue

        match = MACRO_RE.match(line)
        if not match:
            continue

        name = match.group("name")
        body = match.group("body")

        # Store the full macro string, including the command name
        full_cmd = f"@{name}={body}"
        macros[name] = full_cmd

    return macros
