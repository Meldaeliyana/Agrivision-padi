class XraySlider {
  constructor() {
    this.slider = document.getElementById("xraySlider");
    this.overlay = document.getElementById("xrayOverlay");
    this.divider = document.getElementById("xrayDivider");
    this.container = document.getElementById("xrayContainer");
    this.origImg = document.getElementById("xrayOriginalImg");
    this.gradImg = document.getElementById("xrayGradcamImg");

    this.slider.addEventListener("input", (e) => this.update(e.target.value));
    window.addEventListener("resize", () => this.syncWidth());
  }

  render(origSrc, gradSrc) {
    this.gradImg.src = gradSrc;
    this.origImg.src = origSrc;
    this.syncWidth();
    this.slider.value = 50;
    this.update(50);
  }

  syncWidth() {
    if (this.container && this.origImg) {
      this.origImg.style.width = `${this.container.offsetWidth}px`;
    }
  }

  update(pct) {
    this.overlay.style.width = `${pct}%`;
    this.divider.style.left = `${pct}%`;
  }
}
