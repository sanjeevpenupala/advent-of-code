"""Print every helper in src/utils.py, grouped by section, with its summary line."""

import ast
import re
from pathlib import Path

UTILS_PATH = Path(__file__).parent.parent / "src" / "utils.py"
SECTION_PATTERN = re.compile(r"^# --- (.+) ---$")


def signature(node: ast.FunctionDef | ast.ClassDef) -> str:
    if isinstance(node, ast.ClassDef):
        init = next(
            (
                item
                for item in node.body
                if isinstance(item, ast.FunctionDef) and item.name == "__init__"
            ),
            None,
        )
        if init is None:
            return node.name
        param_names = [arg.arg for arg in init.args.args[1:]]
    else:
        param_names = [arg.arg for arg in node.args.args + node.args.kwonlyargs]
    return f"{node.name}({', '.join(param_names)})"


def main() -> None:
    source = UTILS_PATH.read_text()
    section_by_line = {
        line_number: match.group(1)
        for line_number, line in enumerate(source.splitlines(), start=1)
        if (match := SECTION_PATTERN.match(line))
    }
    helpers = [
        node
        for node in ast.parse(source).body
        if isinstance(node, (ast.FunctionDef, ast.ClassDef))
    ]
    signatures = [signature(helper) for helper in helpers]
    width = max(map(len, signatures))

    section_lines = sorted(section_by_line)
    current_section = None
    for helper, helper_signature in zip(helpers, signatures, strict=True):
        section = next(
            (
                section_by_line[line]
                for line in reversed(section_lines)
                if line < helper.lineno
            ),
            "Other",
        )
        if section != current_section:
            print(f"\n{section}")
            current_section = section
        summary = (ast.get_docstring(helper) or "").split("\n", 1)[0]
        print(f"  {helper_signature.ljust(width)}  {summary}")
    print("\nImport with: from src.utils import <name>")


if __name__ == "__main__":
    main()
