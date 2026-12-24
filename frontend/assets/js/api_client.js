const ApiClient = {
  async checkHealth() {
    const res = await fetch(`${APP_CONFIG.API_V1}/health`);
    if (!res.ok) throw new Error("Offline");
    return await res.json();
  },
  async predictLeaf(fileOrBlob, filename) {
    const form = new FormData();
    form.append("file", fileOrBlob, filename);
    const res = await fetch(`${APP_CONFIG.API_V1}/predict`, { method: "POST", body: form });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Gagal menganalisis gambar.");
    return data;
  },
  async getHistory() {
    const res = await fetch(`${APP_CONFIG.API_V1}/history?limit=8`);
    return res.ok ? await res.json() : [];
  },
  async clearHistory() {
    await fetch(`${APP_CONFIG.API_V1}/history`, { method: "DELETE" });
  },
};
