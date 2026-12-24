class UploadHandler {
  constructor(onFileReady) {
    this.onFileReady = onFileReady;
    this.file = null;
    this.filename = "";
    this.dropzone = document.getElementById("dropzone");
    this.fileInput = document.getElementById("fileInput");
    this.promptEl = document.getElementById("dropzonePrompt");
    this.previewWrap = document.getElementById("previewWrapper");
    this.previewImg = document.getElementById("previewImage");
    this.nameLabel = document.getElementById("selectedFileName");
    this._bindEvents();
  }

  _bindEvents() {
    document.getElementById("browseBtn").addEventListener("click", (e) => {
      e.stopPropagation();
      this.fileInput.click();
    });
    this.dropzone.addEventListener("click", () => { if (!this.file) this.fileInput.click(); });
    this.fileInput.addEventListener("change", (e) => { if (e.target.files[0]) this.setFile(e.target.files[0]); });
    this.dropzone.addEventListener("dragover", (e) => { e.preventDefault(); this.dropzone.classList.add("dragover"); });
    this.dropzone.addEventListener("dragleave", () => this.dropzone.classList.remove("dragover"));
    this.dropzone.addEventListener("drop", (e) => {
      e.preventDefault();
      this.dropzone.classList.remove("dragover");
      if (e.dataTransfer.files[0]) this.setFile(e.dataTransfer.files[0]);
    });
    document.getElementById("resetBtn").addEventListener("click", (e) => {
      e.stopPropagation();
      this.reset();
    });
  }

  setFile(fileBlob, overrideName = null) {
    this.file = fileBlob;
    this.filename = overrideName || fileBlob.name || "daun_padi.jpg";
    const reader = new FileReader();
    reader.onload = (e) => {
      this.previewImg.src = e.target.result;
      this.nameLabel.textContent = this.filename;
      this.promptEl.classList.add("hidden");
      this.previewWrap.classList.remove("hidden");
      this.onFileReady(true);
    };
    reader.readAsDataURL(fileBlob);
  }

  reset() {
    this.file = null;
    this.fileInput.value = "";
    this.previewWrap.classList.add("hidden");
    this.promptEl.classList.remove("hidden");
    this.onFileReady(false);
  }
}
