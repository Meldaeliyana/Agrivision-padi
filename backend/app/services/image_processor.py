import base64
import cv2
import numpy as np
from app.core.config import settings
from app.core.exceptions import InvalidImageError


def preprocess_uploaded_image(image_bytes: bytes) -> tuple[np.ndarray, np.ndarray, str]:
    np_arr = np.frombuffer(image_bytes, np.uint8)
    original_bgr = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    if original_bgr is None:
        raise InvalidImageError("File bukan gambar yang valid atau korup.")

    rgb_img = cv2.cvtColor(original_bgr, cv2.COLOR_BGR2RGB)
    resized = cv2.resize(rgb_img, (settings.IMAGE_SIZE, settings.IMAGE_SIZE), interpolation=cv2.INTER_AREA)
    img_batch = np.expand_dims(resized.astype(np.float32), axis=0)

    _, buf = cv2.imencode(".jpg", original_bgr, [int(cv2.IMWRITE_JPEG_QUALITY), 90])
    orig_b64 = f"data:image/jpeg;base64,{base64.b64encode(buf).decode('utf-8')}"
    return img_batch, original_bgr, orig_b64
