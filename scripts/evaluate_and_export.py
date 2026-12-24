import json
import os
import pathlib
import pickle
import shutil
from dotenv import load_dotenv

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")
os.environ["KAGGLEHUB_CACHE"] = str(ROOT_DIR / "dataset_cache")
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"

import kagglehub  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import seaborn as sns  # noqa: E402
from sklearn.metrics import classification_report, confusion_matrix  # noqa: E402
import tensorflow as tf  # noqa: E402

MODELS_DIR = ROOT_DIR / "backend" / "models"
DOCS_EVAL_DIR = ROOT_DIR / "docs" / "hasil_evaluasi"
SAMPLES_DIR = ROOT_DIR / "frontend" / "assets" / "images" / "sample_leaves"

DOCS_EVAL_DIR.mkdir(parents=True, exist_ok=True)
SAMPLES_DIR.mkdir(parents=True, exist_ok=True)


def main():
    resnet_model = tf.keras.models.load_model(MODELS_DIR / "resnet50_padi.keras")
    effnet_model = tf.keras.models.load_model(MODELS_DIR / "efficientnetb0_padi.keras")

    with open(MODELS_DIR / "class_indices.json", encoding="utf-8") as f:
        class_indices = json.load(f)
    class_names = [class_indices[str(i)] for i in range(len(class_indices))]

    with open(MODELS_DIR / "training_histories.pkl", "rb") as f:
        histories = pickle.load(f)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    axes[0].plot(histories["resnet50"]["val_accuracy"], label="ResNet50 (Val Acc)", marker="o")
    axes[0].plot(histories["efficientnetb0"]["val_accuracy"], label="EfficientNetB0 (Val Acc)", marker="s")
    axes[0].set_title("Perbandingan Validation Accuracy per Epoch", fontweight="bold")
    axes[0].set_xlabel("Epoch")
    axes[0].set_ylabel("Accuracy")
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(histories["resnet50"]["val_loss"], label="ResNet50 (Val Loss)", marker="o")
    axes[1].plot(histories["efficientnetb0"]["val_loss"], label="EfficientNetB0 (Val Loss)", marker="s")
    axes[1].set_title("Perbandingan Validation Loss per Epoch", fontweight="bold")
    axes[1].set_xlabel("Epoch")
    axes[1].set_ylabel("Loss")
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(DOCS_EVAL_DIR / "kurva_training_resnet_vs_effnet.png", dpi=300)
    plt.close()

    dataset_path = kagglehub.dataset_download("nirmalsankalana/rice-leaf-disease-image")
    data_dir = pathlib.Path(dataset_path)
    subdirs = [d for d in data_dir.iterdir() if d.is_dir()]
    if len(subdirs) == 1:
        data_dir = subdirs[0]

    val_ds = tf.keras.utils.image_dataset_from_directory(
        data_dir,
        validation_split=0.2,
        subset="validation",
        seed=42,
        image_size=(224, 224),
        batch_size=16,
        shuffle=False,
    )

    y_true = np.concatenate([y for _, y in val_ds], axis=0)
    y_pred_res = np.argmax(resnet_model.predict(val_ds, verbose=0), axis=1)
    y_pred_eff = np.argmax(effnet_model.predict(val_ds, verbose=0), axis=1)

    rep_res = classification_report(y_true, y_pred_res, target_names=class_names, output_dict=True)
    rep_eff = classification_report(y_true, y_pred_eff, target_names=class_names, output_dict=True)

    print("\n=== LAPORAN KLASIFIKASI RESNET50 ===")
    print(classification_report(y_true, y_pred_res, target_names=class_names))

    cm = confusion_matrix(y_true, y_pred_res)
    plt.figure(figsize=(7, 6))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Greens", xticklabels=class_names, yticklabels=class_names)
    plt.title("Confusion Matrix — ResNet50 + Custom ANN", fontweight="bold")
    plt.xlabel("Prediksi Model")
    plt.ylabel("Label Sebenarnya")
    plt.tight_layout()
    plt.savefig(DOCS_EVAL_DIR / "confusion_matrix_resnet50.png", dpi=300)
    plt.close()

    metrics_payload = {
        "resnet50": {
            "accuracy": round(rep_res["accuracy"] * 100, 2),
            "macro_f1": round(rep_res["macro avg"]["f1-score"] * 100, 2),
            "train_time_sec": round(histories["resnet50"]["train_time_sec"], 1),
        },
        "efficientnetb0": {
            "accuracy": round(rep_eff["accuracy"] * 100, 2),
            "macro_f1": round(rep_eff["macro avg"]["f1-score"] * 100, 2),
            "train_time_sec": round(histories["efficientnetb0"]["train_time_sec"], 1),
        },
    }
    with open(MODELS_DIR / "evaluation_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics_payload, f, indent=2)

    for cname in class_names:
        first_img = next((data_dir / cname).glob("*.*"))
        clean_name = cname.lower().replace(" ", "_")
        if "bacterial" in clean_name:
            clean_name = "bacterial_blight"
        elif "brown" in clean_name:
            clean_name = "brown_spot"
        elif "blast" in clean_name:
            clean_name = "blast"
        elif "tungro" in clean_name:
            clean_name = "tungro"
        shutil.copy(first_img, SAMPLES_DIR / f"{clean_name}.jpg")

    print(f"[OK] Grafik evaluasi tersimpan di: {DOCS_EVAL_DIR}")
    print(f"[OK] 4 foto sampel tersimpan di: {SAMPLES_DIR}")


if __name__ == "__main__":
    main()
