// Smooth, eased scrolling to in-page sections.
// Exposed as window.smoothScrollTo(id, duration) and called from the navbar.

(function () {
  const DEFAULT_DURATION = 800; // ms

  // Slow start, fast middle, slow finish.
  const easeInOutCubic = (t) =>
    t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;

  let frame = null;

  // Pass no id (or null) to scroll back to the top of the page.
  window.smoothScrollTo = function (id = null, duration = DEFAULT_DURATION) {
    const start = window.scrollY;
    let end = 0;

    if (id) {
      const target = document.getElementById(id);
      if (!target) return;
      // Honor the element's scroll-margin-top so it lands below the fixed navbar.
      const offset = parseFloat(getComputedStyle(target).scrollMarginTop) || 0;
      end = target.getBoundingClientRect().top + start - offset;
    }
    const distance = end - start;

    // Keep the URL in sync without triggering the browser's instant jump.
    history.pushState(null, "", id ? "#" + id : location.pathname + location.search);

    if (frame) cancelAnimationFrame(frame);

    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduceMotion || Math.abs(distance) < 1) {
      window.scrollTo(0, end);
      return;
    }

    let startTime = null;
    const step = (now) => {
      if (startTime === null) startTime = now;
      const progress = Math.min((now - startTime) / duration, 1);
      window.scrollTo(0, start + distance * easeInOutCubic(progress));
      frame = progress < 1 ? requestAnimationFrame(step) : null;
    };
    frame = requestAnimationFrame(step);
  };
})();
