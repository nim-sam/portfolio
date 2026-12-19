// Switches each media carousel between two layouts:
//   scroll: slides keep their fixed height and overflow horizontally (arrows shown)
//   fit:    everything fits, so slides grow to fill the width (arrows hidden)
// The choice is computed from each slide's aspect ratio, not its rendered size,
// so switching layouts can't feed back into the measurement.
// Clicking an image slide opens it in the shared lightbox.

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

  // ---- lightbox: clicking an image slide picks it up (assets/js/lightbox.js)

  const SLIDE_RADIUS = 6; // px, matches the slide's border radius in carousel.py

  // Bring a slide fully into view inside its track (instantly).
  function scrollIntoTrack(track, slide) {
    const t = track.getBoundingClientRect(), r = slide.getBoundingClientRect();
    if (r.left < t.left) track.scrollLeft -= t.left - r.left;
    else if (r.right > t.right) track.scrollLeft += r.right - t.right;
  }

  function openSlide(track, slide) {
    // Images and GIFs only: videos keep their own inline controls.
    const slides = Array.from(track.children).filter((s) => s.querySelector("img"));
    const start = slides.indexOf(slide);
    if (start < 0 || !window.Lightbox) return;
    window.Lightbox.open({
      count: slides.length,
      start,
      item: (i) => {
        const img = slides[i].querySelector("img");
        return { src: img.getAttribute("src"), alt: img.alt };
      },
      element: (i) => slides[i],
      place: (i) => {
        const r = slides[i].getBoundingClientRect();
        return {
          cx: r.left + r.width / 2,
          cy: r.top + r.height / 2,
          w: r.width,
          h: r.height,
          radius: SLIDE_RADIUS,
          fit: "contain",
        };
      },
      reveal: (i) => scrollIntoTrack(track, slides[i]),
    });
  }

  function bindLightbox(carousel) {
    const track = carousel.querySelector("[data-carousel-track]");
    if (!track) return;
    const slideOf = (e) => {
      const slide = e.target.closest(".carousel-slide");
      return slide && slide.querySelector("img") ? slide : null;
    };
    track.addEventListener("click", (e) => {
      const slide = slideOf(e);
      if (slide) openSlide(track, slide);
    });
    track.addEventListener("keydown", (e) => {
      const slide = slideOf(e);
      if (slide && (e.key === "Enter" || e.key === " ")) {
        e.preventDefault();
        openSlide(track, slide);
      }
    });
  }

  const resizes = new ResizeObserver((entries) => entries.forEach((e) => update(e.target)));
  const seen = new WeakSet();

  // Carousels are rendered by React after load, so watch for new ones.
  function scan() {
    document.querySelectorAll("[data-carousel]").forEach((c) => {
      if (seen.has(c)) return;
      seen.add(c);
      bindLightbox(c);
      resizes.observe(c);
      update(c);
    });
  }

  new MutationObserver(scan).observe(document.documentElement, { childList: true, subtree: true });
  scan();
})();
