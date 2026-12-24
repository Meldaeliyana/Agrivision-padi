import base64
import cv2
import numpy as np
import tensorflow as tf


def _find_last_conv_layer(model: tf.keras.Model) -> str:
    for name in ["conv5_block3_out", "conv5_block3_3_conv", "top_activation"]:
        if name in {layer.name for layer in model.layers}:
            return name
    for layer in reversed(model.layers):
        try:
            if len(layer.output.shape) == 4:
                return layer.name
        except Exception:
            continue
    raise ValueError("Layer konvolusi 4D tidak ditemukan.")


def generate_gradcam(model: tf.keras.Model, img_batch: np.ndarray, original_bgr: np.ndarray, pred_idx: int) -> tuple[str, float]:
    last_conv = model.get_layer(_find_last_conv_layer(model))
    grad_model = tf.keras.Model(inputs=model.inputs, outputs=[last_conv.output, model.output])

    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_batch, training=False)
        if isinstance(predictions, list):
            predictions = predictions[0]
        class_channel = predictions[:, pred_idx]

    grads = tape.gradient(class_channel, conv_outputs)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
    heatmap = tf.squeeze(conv_outputs[0] @ pooled_grads[..., tf.newaxis])
    heatmap = (tf.maximum(heatmap, 0) / (tf.math.reduce_max(heatmap) + 1e-8)).numpy()

    h, w = original_bgr.shape[:2]
    heatmap_resized = cv2.resize(heatmap, (w, h))
    infected_pct = round(float(np.sum(heatmap_resized > 0.50) / (h * w) * 100.0), 2)

    heatmap_color = cv2.applyColorMap(np.uint8(255 * heatmap_resized), cv2.COLORMAP_JET)
    overlay = cv2.addWeighted(original_bgr, 0.58, heatmap_color, 0.42, 0)

    _, buf = cv2.imencode(".jpg", overlay, [int(cv2.IMWRITE_JPEG_QUALITY), 90])
    b64_url = f"data:image/jpeg;base64,{base64.b64encode(buf).decode('utf-8')}"
    return b64_url, infected_pct
