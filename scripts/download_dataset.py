import os
import pathlib
from dotenv import load_dotenv
from PIL import Image
import matplotlib.pyplot as plt
import seaborn as sns

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")

cache_dir = ROOT_DIR / "dataset_cache"
cache_dir.mkdir(parents=True, exist_ok=True)
os.environ["KAGGLEHUB_CACHE"] = str(cache_dir)

import kagglehub  # noqa: E402


def get_dataset_dir() -> pathlib.Path:
    print("Mengunduh / memverifikasi dataset Rice Leaf Disease dari Kaggle ke Drive D:...")
    dataset_path = kagglehub.dataset_download("nirmalsankalana/rice-leaf-disease-image")
    data_dir = pathlib.Path(dataset_path)
    subdirs = [d for d in data_dir.iterdir() if d.is_dir()]
    if len(subdirs) == 1:
        data_dir = subdirs[0]
    return data_dir


def audit_and_plot(data_dir: pathlib.Path):
    class_counts = {}
    corrupted = 0

    for class_folder in sorted(data_dir.iterdir()):
        if not class_folder.is_dir():
            continue
        valid = 0
        for img_file in class_folder.glob("*.*"):
            try:
                with Image.open(img_file) as img:
                    img.verify()
                valid += 1
            except Exception:
                corrupted += 1
                img_file.unlink()
        class_counts[class_folder.name] = valid

    print("\n=== HASIL AUDIT DATASET PADI ===")
    for cls, count in class_counts.items():
        print(f"  - {cls}: {count} citra valid")
    print(f"Total Citra Valid : {sum(class_counts.values())}")
    print(f"File Rusak Dihapus: {corrupted}")

    docs_eval_dir = ROOT_DIR / "docs" / "hasil_evaluasi"
    docs_eval_dir.mkdir(parents=True, exist_ok=True)
    output_chart = docs_eval_dir / "distribusi_dataset_padi.png"

    plt.figure(figsize=(8, 5))
    sns.barplot(
        x=list(class_counts.keys()),
        y=list(class_counts.values()),
        palette="crest",
        hue=list(class_counts.keys()),
        legend=False,
    )
    plt.title("Distribusi Dataset Penyakit Daun Padi (Kaggle)", fontsize=13, fontweight="bold")
    plt.xlabel("Kelas Penyakit")
    plt.ylabel("Jumlah Gambar")
    for idx, val in enumerate(class_counts.values()):
        plt.text(idx, val + 20, str(val), ha="center", fontweight="bold")
    plt.tight_layout()
    plt.savefig(output_chart, dpi=300)
    plt.close()
    print(f"Grafik distribusi disimpan ke: {output_chart}")


if __name__ == "__main__":
    ds_dir = get_dataset_dir()
    print(f"Lokasi dataset siap pakai: {ds_dir}")
    audit_and_plot(ds_dir)
