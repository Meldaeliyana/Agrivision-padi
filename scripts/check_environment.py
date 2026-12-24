import pathlib
import sys

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
MODELS_DIR = ROOT_DIR / "backend" / "models"

print(f"Python Version : {sys.version.split()[0]}")
for pkg in ["fastapi", "tensorflow", "cv2", "kagglehub", "sklearn"]:
    try:
        mod = __import__(pkg)
        print(f"Package {pkg:<11}: OK ({getattr(mod, '__version__', 'installed')})")
    except ImportError:
        print(f"Package {pkg:<11}: BELUM TERINSTALL")

print("\nStatus Artefak Model:")
for fname in ["resnet50_padi.keras", "efficientnetb0_padi.keras", "class_indices.json", "evaluation_metrics.json"]:
    exists = (MODELS_DIR / fname).exists()
    print(f"  - {fname:<28}: {'ADA' if exists else 'BELUM ADA'}")
