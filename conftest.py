# Makes common/tb importable when pytest collects tb/test_*.py files.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "common" / "tb"))
