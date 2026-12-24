document.addEventListener("DOMContentLoaded", async () => {
  const statusPill = document.getElementById("serverStatusPill");
  const statusText = document.getElementById("serverStatusText");
  const analyzeBtn = document.getElementById("analyzeBtn");
  const analyzeBtnText = document.getElementById("analyzeBtnText");
  const spinner = document.getElementById("loadingSpinner");
  const errorBanner = document.getElementById("errorBanner");

  const xray = new XraySlider();
  const uploader = new UploadHandler((ready) => {
    analyzeBtn.disabled = !ready;
    errorBanner.classList.add("hidden");
  });

  try {
    const health = await ApiClient.checkHealth();
    statusPill.classList.add(health.models_loaded ? "online" : "offline");
    statusText.textContent = health.models_loaded ? "Server & Model AI Siap" : "Model .keras Belum Dilatih";
  } catch {
    statusPill.classList.add("offline");
    statusText.textContent = "Server Backend Mati";
  }

  await HistoryManager.refresh();

  document.getElementById("clearHistoryBtn").addEventListener("click", async () => {
    await ApiClient.clearHistory();
    await HistoryManager.refresh();
  });

  document.querySelectorAll(".sample-btn").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const res = await fetch(btn.dataset.sample);
      if (!res.ok) {
        errorBanner.textContent = "Foto sampel belum ada. Jalankan python scripts/evaluate_and_export.py terlebih dahulu.";
        errorBanner.classList.remove("hidden");
        return;
      }
      const blob = await res.blob();
      uploader.setFile(blob, btn.dataset.name);
    });
  });

  analyzeBtn.addEventListener("click", async () => {
    if (!uploader.file) return;
    analyzeBtn.disabled = true;
    spinner.classList.remove("hidden");
    analyzeBtnText.textContent = "Menganalisis ResNet50, EfficientNetB0 & Grad-CAM...";
    errorBanner.classList.add("hidden");

    try {
      const data = await ApiClient.predictLeaf(uploader.file, uploader.filename);
      document.getElementById("emptyState").classList.add("hidden");
      document.getElementById("resultsContent").classList.remove("hidden");

      document.getElementById("diagnosisTitle").textContent = data.treatment.disease_name_id;
      document.getElementById("scientificPathogen").textContent = data.treatment.scientific_pathogen;
      document.getElementById("agreementStatus").textContent = data.agreement_status;

      const sevBadge = document.getElementById("severityBadge");
      sevBadge.textContent = data.severity.severity_level;
      sevBadge.style.backgroundColor = data.severity.severity_badge_color;
      document.getElementById("infectedPercent").textContent = `${data.severity.infected_area_percent}%`;

      xray.render(data.original_image_base64, data.gradcam_overlay_base64);

      document.getElementById("resPredClass").textContent = data.resnet50.predicted_class;
      document.getElementById("resConf").textContent = `${data.resnet50.confidence}%`;
      document.getElementById("resTime").textContent = `${data.resnet50.inference_time_ms} ms`;

      document.getElementById("effPredClass").textContent = data.efficientnetb0.predicted_class;
      document.getElementById("effConf").textContent = `${data.efficientnetb0.confidence}%`;
      document.getElementById("effTime").textContent = `${data.efficientnetb0.inference_time_ms} ms`;

      ChartsManager.render(data.resnet50.all_probabilities, data.efficientnetb0.all_probabilities);

      document.getElementById("symptomsText").textContent = data.treatment.symptoms_summary;
      document.getElementById("impactText").textContent = data.treatment.impact_if_untreated;

      const fillList = (id, arr) => {
        const ul = document.getElementById(id);
        ul.innerHTML = arr.map((t) => `<li>${t}</li>`).join("");
      };
      fillList("organicList", data.treatment.organic_cultural_actions);
      fillList("chemicalList", data.treatment.chemical_active_ingredients);
      fillList("preventionList", data.treatment.prevention_tips);

      await HistoryManager.refresh();
    } catch (err) {
      errorBanner.textContent = err.message;
      errorBanner.classList.remove("hidden");
    } finally {
      analyzeBtn.disabled = false;
      spinner.classList.add("hidden");
      analyzeBtnText.textContent = "Mulai Analisis AI (ResNet50 vs EfficientNetB0)";
    }
  });
});
