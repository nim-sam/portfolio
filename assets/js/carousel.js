// Switches each media carousel between two layouts:
//   scroll: slides keep their fixed height and overflow horizontally (arrows shown)
//   fit:    everything fits, so slides grow to fill the width (arrows hidden)
// The choice is computed from each slide's aspect ratio, not its rendered size,
// so switching layouts can't feed back into the measurement.

(function () {
  function update(carousel) {
    const track = carousel.querySelector("[data-carousel-track]");
    if (!track) return;
    const slides = Array.from(track.children);
    const height = parseFloat(carousel.dataset.slideHeight) || 0;
    const gap = parseFloat(getComputedStyle(track).columnGap) || 0;
    const natural =
      slides.reduce((sum, s) => sum + (parseFloat(s.dataset.aspect) || 1) * height, 0) +
      gap * Math.max(slides.length - 1, 0);
    carousel.dataset.mode = natural > track.clientWidth + 1 ? "scroll" : "fit";
  }

  const resizes = new ResizeObserver((entries) => entries.forEach((e) => update(e.target)));
  const seen = new WeakSet();

  // Carousels are rendered by React after load, so watch for new ones.
  function scan() {
    document.querySelectorAll("[data-carousel]").forEach((c) => {
      if (seen.has(c)) return;
      seen.add(c);
      resizes.observe(c);
      update(c);
    });
  }

  new MutationObserver(scan).observe(document.documentElement, { childList: true, subtree: true });
  scan();
})();
