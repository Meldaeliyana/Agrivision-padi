document.addEventListener("DOMContentLoaded", () => {
  const btn = document.getElementById("printReportBtn");
  if (btn) btn.addEventListener("click", () => window.print());
});
