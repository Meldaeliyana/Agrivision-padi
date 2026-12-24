const ChartsManager = {
  instance: null,
  render(resnetProbs, effnetProbs) {
    const ctx = document.getElementById("comparisonChart").getContext("2d");
    const labels = Object.keys(resnetProbs);
    if (this.instance) this.instance.destroy();

    this.instance = new Chart(ctx, {
      type: "bar",
      data: {
        labels,
        datasets: [
          { label: "ResNet50 (%)", data: labels.map((l) => resnetProbs[l] ?? 0), backgroundColor: "#15803d", borderRadius: 6 },
          { label: "EfficientNetB0 (%)", data: labels.map((l) => effnetProbs[l] ?? 0), backgroundColor: "#0284c7", borderRadius: 6 },
        ],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { position: "bottom", labels: { boxWidth: 12, font: { size: 11 } } } },
        scales: { y: { beginAtZero: true, max: 100, ticks: { callback: (v) => `${v}%` } } },
      },
    });
  },
};
