import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).resolve().parent
sys.path.insert(0, str(project_root))

print("Testing imports...")
print("Project root:", project_root)

try:
    from backend.services.intelligence_engine import IntelligenceEngine
    print("✓ IntelligenceEngine imported successfully")
except Exception as e:
    print(f"✗ IntelligenceEngine import failed: {e}")
    import traceback
    traceback.print_exc()

try:
    from backend.app import app
    print("✓ FastAPI app imported successfully")
except Exception as e:
    print(f"✗ FastAPI app import failed: {e}")
    import traceback
    traceback.print_exc()
