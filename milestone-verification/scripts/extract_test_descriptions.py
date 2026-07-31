from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path


def _humanize_test_name(name: str) -> str:
    base = name.removeprefix("test_")
    text = " ".join(base.split("_")).strip()
    if not text:
        return "Unnamed test behavior"
    return text[0].upper() + text[1:]


def _parse_test_descriptions(path: Path) -> list[dict[str, str]]:
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    out: list[dict[str, str]] = []
    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        if not node.name.startswith("test_"):
            continue
        doc = ast.get_docstring(node) or ""
        line = doc.strip().splitlines()[0].strip() if doc.strip() else _humanize_test_name(node.name)
        out.append(
            {
                "id": f"{path.as_posix()}::{node.name}",
                "description": line,
            }
        )
    return out


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract human-readable behavior descriptions from pytest test functions."
    )
    parser.add_argument("files", nargs="+", help="Python test files to parse.")
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format.",
    )
    args = parser.parse_args()

    rows: list[dict[str, str]] = []
    for raw in args.files:
        path = Path(raw)
        if not path.exists():
            continue
        rows.extend(_parse_test_descriptions(path))

    if args.format == "json":
        print(json.dumps(rows, indent=2))
        return 0

    print("## Verified Behaviors (Parsed from Tests)")
    if not rows:
        print("- No test descriptions found.")
        return 0
    for row in rows:
        print(f"- `{row['id']}`: {row['description']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
