import sys
from pathlib import Path

# Add project root to path
ROOT = Path(__file__).resolve().parent
sys.path.append(str(ROOT))

# Add src folder to path
SRC = ROOT / "src"
sys.path.append(str(SRC))
