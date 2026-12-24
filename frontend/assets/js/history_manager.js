const HistoryManager = {
  async refresh() {
    const container = document.getElementById("historyList");
    const items = await ApiClient.getHistory();
    if (!items.length) {
      container.innerHTML = `<p style="font-size:0.8rem;color:#64748b;">Belum ada riwayat pemindaian.</p>`;
      return;
    }
    container.innerHTML = items
      .map(
        (item) => `
        <div class="history-item">
          <div>
            <strong>${item.primary_diagnosis}</strong>
            <div style="font-size:0.72rem;color:#64748b;">${item.filename} • ${item.severity_level} (${item.infected_area_percent}%)</div>
          </div>
          <span class="badge-green">${item.resnet_confidence}%</span>
        </div>`
      )
      .join("");
  },
};
