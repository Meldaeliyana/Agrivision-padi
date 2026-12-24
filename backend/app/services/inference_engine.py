import time
import numpy as np
from sqlalchemy.orm import Session
from app.core.exceptions import ModelNotReadyError
from app.db.models_orm import ScanHistory
from app.schemas.prediction_schema import ModelPredictionDetail, PredictionResponse
from app.services.gradcam_service import generate_gradcam
from app.services.image_processor import preprocess_uploaded_image
from app.services.model_loader import registry
from app.services.severity_service import calculate_severity
from app.services.treatment_service import format_display_name, get_treatment_guide


def _infer_single(model, label: str, img_batch: np.ndarray) -> tuple[ModelPredictionDetail, int]:
    t0 = time.perf_counter()
    preds = model.predict(img_batch, verbose=0)[0]
    ms = round((time.perf_counter() - t0) * 1000.0, 2)

    idx = int(np.argmax(preds))
    pred_name = format_display_name(registry.class_indices[str(idx)])
    conf = round(float(preds[idx]) * 100.0, 2)
    probs = {
        format_display_name(registry.class_indices[str(i)]): round(float(p) * 100.0, 2)
        for i, p in enumerate(preds)
    }
    return ModelPredictionDetail(
        model_name=label,
        predicted_class=pred_name,
        confidence=conf,
        inference_time_ms=ms,
        all_probabilities=probs,
    ), idx


def run_full_diagnosis(image_bytes: bytes, filename: str, db: Session) -> PredictionResponse:
    if not registry.is_loaded:
        raise ModelNotReadyError("Model AI belum siap. Jalankan python scripts/train_models.py terlebih dahulu.")

    img_batch, orig_bgr, orig_b64 = preprocess_uploaded_image(image_bytes)
    res_detail, res_idx = _infer_single(registry.resnet_model, "ResNet50 + Custom ANN", img_batch)
    eff_detail, _ = _infer_single(registry.effnet_model, "EfficientNetB0 + Custom ANN", img_batch)

    if res_detail.predicted_class == eff_detail.predicted_class:
        agreement = f"Sepakat ({res_detail.predicted_class})"
    else:
        agreement = f"Berbeda (ResNet50: {res_detail.predicted_class} vs EfficientNetB0: {eff_detail.predicted_class})"

    gradcam_b64, infected_pct = generate_gradcam(registry.resnet_model, img_batch, orig_bgr, res_idx)
    severity = calculate_severity(infected_pct)
    treatment = get_treatment_guide(res_detail.predicted_class)

    record = ScanHistory(
        filename=filename,
        primary_diagnosis=res_detail.predicted_class,
        resnet_confidence=res_detail.confidence,
        effnet_confidence=eff_detail.confidence,
        severity_level=severity.severity_level,
        infected_area_percent=severity.infected_area_percent,
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return PredictionResponse(
        record_id=record.id,
        filename=filename,
        primary_diagnosis=res_detail.predicted_class,
        agreement_status=agreement,
        resnet50=res_detail,
        efficientnetb0=eff_detail,
        severity=severity,
        gradcam_overlay_base64=gradcam_b64,
        original_image_base64=orig_b64,
        treatment=treatment,
    )
