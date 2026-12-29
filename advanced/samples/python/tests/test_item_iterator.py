from __future__ import annotations

import runpy
from pathlib import Path


def test_item_iterator_imports() -> None:
    # Each Python version has its own rules for the bases of a protocol, and they apply at import.
    sdk = Path(__file__).parents[3] / "sdk"
    package = sdk / "generated" / "python" / "stream-service" / "both"
    assert "ItemIterator" in runpy.run_path(str(package / "_item_iterator.py"))
