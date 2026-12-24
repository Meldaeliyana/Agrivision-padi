import pathlib

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
TARGET_DIRS = [
    ROOT_DIR / "backend" / "storage" / "uploads",
    ROOT_DIR / "backend" / "storage" / "gradcam_outputs",
]

removed = 0
for folder in TARGET_DIRS:
    if folder.exists():
        for item in folder.iterdir():
            if item.name != ".gitkeep" and item.is_file():
                item.unlink()
                removed += 1

print(f"Pembersihan selesai. {removed} file sementara dihapus.")
