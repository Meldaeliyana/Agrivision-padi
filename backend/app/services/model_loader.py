import json
import logging
import tensorflow as tf
from app.core.config import settings

logger = logging.getLogger("agrivision.loader")


class ModelRegistry:
    def __init__(self):
        self.resnet_model = None
        self.effnet_model = None
        self.class_indices = {}
        self.is_loaded = False

    def load_all(self):
        res_path = settings.MODELS_DIR / "resnet50_padi.keras"
        eff_path = settings.MODELS_DIR / "efficientnetb0_padi.keras"
        idx_path = settings.MODELS_DIR / "class_indices.json"

        if not (res_path.exists() and eff_path.exists() and idx_path.exists()):
            logger.warning("Model .keras belum lengkap di %s. Jalankan train_models.py terlebih dahulu.", settings.MODELS_DIR)
            self.is_loaded = False
            return

        with open(idx_path, "r", encoding="utf-8") as f:
            self.class_indices = json.load(f)

        logger.info("Memuat ResNet50 & EfficientNetB0 ke memori...")
        self.resnet_model = tf.keras.models.load_model(res_path, compile=False)
        self.effnet_model = tf.keras.models.load_model(eff_path, compile=False)
        self.is_loaded = True
        logger.info("Seluruh model AI siap melayani prediksi!")


registry = ModelRegistry()
