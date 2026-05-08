"""Lint.py to enforce layer dependency rules."""

import sys
from pathlib import Path

SRC_DIR = Path(__file__).parent / "src"

LAYER_ORDER = ["types", "config", "repo", "service", "runtime", "ui", "providers", "utils"]

STDLIB_MODULES = {"sys", "os", "pathlib", "enum", "typing", "functools", "dataclasses", "copy"}

LAYER_IMPORTS = {
    "types": ["types"],
    "config": ["types", "config"],
    "repo": ["types", "config", "repo"],
    "service": ["types", "config", "repo", "providers", "service"],
    "runtime": ["types", "config", "repo", "service", "providers", "runtime"],
    "ui": ["types", "config", "service", "runtime", "providers", "ui"],
    "providers": ["types", "config", "utils", "providers"],
    "utils": ["utils"],
}


def get_layer(filepath: Path) -> str:
    """Get the layer name for a file."""
    rel_path = filepath.relative_to(SRC_DIR)
    return rel_path.parts[0]


def get_imports(filepath: Path) -> list[str]:
    """Extract import statements from a Python file."""
    imports = []
    try:
        content = filepath.read_text()
        for line in content.splitlines():
            line = line.strip()
            if line.startswith("import ") or line.startswith("from "):
                imports.append(line)
    except Exception:
        pass
    return imports


def check_layer_dependencies() -> list[str]:
    """Check that all files遵守 layer dependency rules."""
    errors = []
    
    for py_file in SRC_DIR.rglob("*.py"):
        layer = get_layer(py_file)
        allowed = LAYER_IMPORTS.get(layer, [])
        
        imports = get_imports(py_file)
        for imp in imports:
            # Skip relative imports
            if imp.startswith("from .") or imp.startswith("from .."):
                continue
            
            # Handle "from module import ..." and "import module"
            if imp.startswith("from "):
                module = imp.split()[1].split(".")[0]
            elif imp.startswith("import "):
                module = imp.split()[1].split(".")[0]
            else:
                continue
            
            # Skip stdlib modules
            if module in STDLIB_MODULES:
                continue
            
            # Only check internal imports from allowed layers
            if module in LAYER_IMPORTS and module not in allowed:
                errors.append(
                    f"{py_file.relative_to(SRC_DIR)}: invalid import '{module}' "
                    f"from layer '{layer}'. Allowed: {allowed}"
                )
    
    return errors


def main() -> int:
    """Run layer dependency checks."""
    errors = check_layer_dependencies()
    
    if errors:
        for err in errors:
            print(f"ERROR: {err}")
        return 1
    
    print("All layer dependencies are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
