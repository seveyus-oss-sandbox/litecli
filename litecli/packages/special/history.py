from __future__ import annotations

import os
from typing import Iterator


def iter_history(path: str) -> Iterator[str]:
    """Yield the queries saved in a prompt_toolkit history file, oldest first."""
    if not os.path.exists(path):
        return
    lines: list[str] = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("+"):
                lines.append(line[1:].rstrip("\n"))
            elif lines:
                yield "\n".join(lines)
                lines = []
    if lines:
        yield "\n".join(lines)


def search_history(path: str, text: str) -> list[str]:
    """Return the saved queries containing *text*, newest first."""
    text = text.lower()
    return [query for query in reversed(list(iter_history(path))) if text in query.lower()]
