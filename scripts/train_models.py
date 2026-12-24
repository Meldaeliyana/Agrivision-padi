import json
import os
import pathlib
import pickle
import time
from dotenv import load_dotenv

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")
os.environ["KAGGLEHUB_CACHE"] = str(ROOT_DIR / "dataset_cache")
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"

import kagglehub  # noqa: E402
import tensorflow as tf  # noqa: E402
from tensorflow import keras  # noqa: E402
from tensorflow.keras import layers  # noqa: E402

MODELS_DIR = ROOT_DIR / "backend" / "models"
MODELS_DIR.mkdir(parents=True, exist_ok=True)

IMG_SIZE = (224, 224)
BATCH_SIZE = 16
SEED = 42


def prepare_datasets():
    dataset_path = kagglehub.dataset_download("nirmalsankalana/rice-leaf-disease-image")
    data_dir = pathlib.Path(dataset_path)
    subdirs = [d for d in data_dir.iterdir() if d.is_dir()]
    if len(subdirs) == 1:
        data_dir = subdirs[0]

    train_ds = tf.keras.utils.image_dataset_from_directory(
        data_dir,
        validation_split=0.2,
        subset="training",
        seed=SEED,
        image_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="categorical",
    )
    val_ds = tf.keras.utils.image_dataset_from_directory(
        data_dir,
        validation_split=0.2,
        subset="validation",
        seed=SEED,
        image_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="categorical",
    )

    class_names = train_ds.class_names
    class_indices = {str(i): name for i, name in enumerate(class_names)}
    with open(MODELS_DIR / "class_indices.json", "w", encoding="utf-8") as f:
        json.dump(class_indices, f, indent=2)

    AUTOTUNE = tf.data.AUTOTUNE
    train_ds = train_ds.shuffle(512).prefetch(AUTOTUNE)
    val_ds = val_ds.prefetch(AUTOTUNE)
    return train_ds, val_ds, len(class_names)


def build_hybrid_model(backbone_type: str, num_classes: int):
    data_augmentation = keras.Sequential(
        [
            layers.RandomFlip("horizontal_and_vertical"),
            layers.RandomRotation(0.2),
            layers.RandomZoom(0.15),
            layers.RandomContrast(0.15),
        ],
        name="data_augmentation",
    )

    inputs = keras.Input(shape=(224, 224, 3), name="input_image")
    x = data_augmentation(inputs)

    if backbone_type == "resnet50":
        x = tf.keras.applications.resnet50.preprocess_input(x)
        base_model = tf.keras.applications.ResNet50(
            include_top=False, weights="imagenet", input_tensor=x
        )
    elif backbone_type == "efficientnetb0":
        x = tf.keras.applications.efficientnet.preprocess_input(x)
        base_model = tf.keras.applications.EfficientNetB0(
            include_top=False, weights="imagenet", input_tensor=x
        )
    else:
        raise ValueError("Backbone tidak valid")

    for layer in base_model.layers:
        layer.trainable = False

    feat = layers.GlobalAveragePooling2D(name="gap")(base_model.output)
    feat = layers.BatchNormalization(name="ann_bn")(feat)
    feat = layers.Dense(256, activation="relu", name="ann_dense_256")(feat)
    feat = layers.Dropout(0.4, name="ann_dropout_1")(feat)
    feat = layers.Dense(128, activation="relu", name="ann_dense_128")(feat)
    feat = layers.Dropout(0.3, name="ann_dropout_2")(feat)
    outputs = layers.Dense(num_classes, activation="softmax", name="predictions")(feat)

    model = keras.Model(inputs=inputs, outputs=outputs, name=f"{backbone_type}_padi")
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=1e-3),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    return model, base_model


def train_and_save(model, base_model, train_ds, val_ds, save_filename: str, epochs_head=8, epochs_ft=4):
    print(f"\n{'='*60}\nMELATIH MODEL: {save_filename}\n{'='*60}")
    start_t = time.time()

    callbacks = [
        keras.callbacks.EarlyStopping(monitor="val_accuracy", patience=3, restore_best_weights=True),
        keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=2, min_lr=1e-6),
    ]

    h1 = model.fit(train_ds, validation_data=val_ds, epochs=epochs_head, callbacks=callbacks)

    for layer in base_model.layers[-30:]:
        if not isinstance(layer, layers.BatchNormalization):
            layer.trainable = True

    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=1e-5),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    h2 = model.fit(train_ds, validation_data=val_ds, epochs=epochs_ft, callbacks=callbacks)

    elapsed = time.time() - start_t
    _, val_acc = model.evaluate(val_ds, verbose=0)

    out_path = MODELS_DIR / save_filename
    model.save(out_path)
    print(f"\n[OK] Model tersimpan di: {out_path}")
    print(f"[OK] Akurasi Validasi: {val_acc*100:.2f}% | Waktu Training: {elapsed:.1f} detik")

    return {
        "accuracy": h1.history["accuracy"] + h2.history["accuracy"],
        "val_accuracy": h1.history["val_accuracy"] + h2.history["val_accuracy"],
        "loss": h1.history["loss"] + h2.history["loss"],
        "val_loss": h1.history["val_loss"] + h2.history["val_loss"],
        "val_acc_final": float(val_acc),
        "train_time_sec": float(elapsed),
    }


if __name__ == "__main__":
    print("GPU Terdeteksi:", tf.config.list_physical_devices("GPU"))
    train_data, val_data, n_classes = prepare_datasets()

    res_model, res_base = build_hybrid_model("resnet50", n_classes)
    hist_res = train_and_save(res_model, res_base, train_data, val_data, "resnet50_padi.keras")

    eff_model, eff_base = build_hybrid_model("efficientnetb0", n_classes)
    hist_eff = train_and_save(eff_model, eff_base, train_data, val_data, "efficientnetb0_padi.keras")

    with open(MODELS_DIR / "training_histories.pkl", "wb") as f:
        pickle.dump({"resnet50": hist_res, "efficientnetb0": hist_eff}, f)

    print("\nSELURUH TRAINING SELESAI! Lanjut jalankan: python scripts/evaluate_and_export.py")
