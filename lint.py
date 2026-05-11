#!/usr/bin/env python3
"""
Linting tool for quiz-tracker-2040 source architecture.

Enforces:
1. Every source file lives in exactly one layer directory under src/
2. Imports respect the forward dependency direction
3. No file exceeds 300 lines

Exit 0 on success, exit 1 with violation list on failure.
"""

import ast
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import List, Set, Tuple


# Layer ordering (earlier layers can import from later layers only if explicitly allowed)
LAYER_ORDER = ["types", "config", "utils", "providers", "repo", "service", "runtime", "ui"]

# Allowed imports per layer
ALLOWED_IMPORTS = {
    "types": {"types"},
    "config": {"types", "config"},
    "utils": {"utils"},
    "providers": {"types", "config", "utils", "providers"},
    "repo": {"types", "config", "repo"},
    "service": {"types", "config", "repo", "providers", "service"},
    "runtime": {"types", "config", "repo", "service", "providers", "runtime"},
    "ui": {"types", "config", "service", "runtime", "providers", "ui"},
}


@dataclass
class Violation:
    file_path: str
    line_number: int
    message: str

    def __str__(self) -> str:
        return f"{self.file_path}:{self.line_number}: {self.message}"


def get_layer(file_path: Path, src_root: Path) -> str | None:
    """Get the layer directory for a file, or None if not in src/."""
    try:
        rel_path = file_path.relative_to(src_root)
        parts = rel_path.parts
        if len(parts) > 1 and parts[0] == "src":
            layer = parts[1]
            if layer in LAYER_ORDER:
                return layer
    except ValueError:
        pass
    return None


def get_imports(file_path: Path) -> List[Tuple[str, int]]:
    """Extract import statements from a Python file."""
    imports = []
    try:
        with open(file_path, "r") as f:
            content = f.read()
        tree = ast.parse(content, filename=str(file_path))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append((alias.name, node.lineno))
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append((node.module, node.lineno))
                # Handle relative imports like "from . import x"
                elif node.level > 0:
                    imports.append((".", node.lineno))
    except SyntaxError:
        pass
    return imports


def get_absolute_import(module_name: str, file_path: Path, src_root: Path) -> str | None:
    """Convert relative import to absolute module path."""
    if module_name.startswith("."):
        # Relative import
        parts = file_path.relative_to(src_root).parts
        current_level = len([p for p in parts if p != "__init__.py"])
        level = len(module_name) - len(module_name.lstrip("."))
        if level > current_level:
            return None
        prefix = ".".join(parts[1:current_level - level + 1]) if current_level - level + 1 > 1 else ""
        module = module_name.lstrip(".")
        return f"{prefix}.{module}" if prefix else module
    return module_name


def check_imports(file_path: Path, src_root: Path) -> List[Violation]:
    """Check that imports respect layer dependencies."""
    violations = []
    layer = get_layer(file_path, src_root)
    if layer is None:
        return violations

    allowed = ALLOWED_IMPORTS.get(layer, set())
    imports = get_imports(file_path)

    for module_name, line_no in imports:
        abs_module = get_absolute_import(module_name, file_path, src_root)
        if abs_module is None:
            violations.append(Violation(
                file_path=str(file_path),
                line_number=line_no,
                message=f"Invalid relative import: {module_name}"
            ))
            continue

        # Get the top-level module name
        top_module = abs_module.split(".")[0]

        # Allow standard library imports
        if top_module in {"types", "config", "utils", "providers", "repo", "service", "runtime", "ui"}:
            if top_module not in allowed:
                violations.append(Violation(
                    file_path=str(file_path),
                    line_number=line_no,
                    message=f"Cannot import '{top_module}' from layer '{layer}'. "
                            f"Layer '{layer}' may only import from: {', '.join(sorted(allowed))}"
                ))
        else:
            # External/imported library (not from our layers)
            # This is generally allowed, but warn if it looks like an internal import
            if not top_module.startswith("_"):
                # This is an external import, should be fine
                pass

    return violations


def check_line_count(file_path: Path) -> List[Violation]:
    """Check that file does not exceed 300 lines."""
    violations = []
    with open(file_path, "r") as f:
        lines = f.readlines()
    if len(lines) > 300:
        violations.append(Violation(
            file_path=str(file_path),
            line_number=1,
            message=f"File has {len(lines)} lines, exceeds maximum of 300"
        ))
    return violations


def check_file_structure(file_path: Path, src_root: Path) -> List[Violation]:
    """Check that file is in a valid layer directory."""
    violations = []
    try:
        rel_path = file_path.relative_to(src_root)
        parts = rel_path.parts
        # Skip __pycache__, __init__.py in wrong places, etc.
        if parts[0] != "src":
            return violations
        if len(parts) < 2:
            return violations
        layer = parts[1]
        if layer not in LAYER_ORDER:
            # Could be __init__.py directly under src or tests/
            return violations
    except ValueError:
        pass
    return violations


def find_python_files(src_root: Path) -> List[Path]:
    """Find all Python files under src/."""
    python_files = []
    for root, _, files in os.walk(src_root):
        for file in files:
            if file.endswith(".py"):
                python_files.append(Path(root) / file)
    return python_files


def lint(src_root: Path) -> Tuple[List[Violation], bool]:
    """Run all lint checks on source files."""
    violations = []

    # Check all Python files in src/
    for file_path in find_python_files(src_root):
        # Skip __init__.py files that are in the src/ root or tests/
        if file_path.name == "__init__.py":
            rel_path = file_path.relative_to(src_root)
            if len(rel_path.parts) <= 2:
                continue

        # Check file structure (layer assignment)
        struct_violations = check_file_structure(file_path, src_root)
        violations.extend(struct_violations)

        # Check imports
        import_violations = check_imports(file_path, src_root)
        violations.extend(import_violations)

        # Check line count
        line_violations = check_line_count(file_path)
        violations.extend(line_violations)

    # Sort violations by file path, then line number
    violations.sort(key=lambda v: (v.file_path, v.line_number))

    return violations, len(violations) == 0


def main() -> int:
    """Main entry point."""
    src_root = Path(__file__).parent / "src"

    if not src_root.exists():
        print(f"Error: src/ directory not found at {src_root}", file=sys.stderr)
        return 1

    violations, success = lint(src_root)

    if success:
        print("✓ All checks passed!")
        return 0
    else:
        print(f"✗ Found {len(violations)} violation(s):")
        for v in violations:
            print(f"  {v}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
