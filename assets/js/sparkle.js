// Discreet sparkles on featured project cards: now and then a small diamond
// glints somewhere on the card's border, then fades away.
//
// Any element with [data-sparkle] gets them. Cards only sparkle while on
// screen, and not at all for visitors who prefer reduced motion.

(function () {
  const MIN_GAP = 900; // ms between sparkles on one card (random in between)
  const MAX_GAP = 2600;
  const LIFE = 1400; // ms one sparkle lasts; keep in sync with styles.css
  const SIZES = [8, 9, 11, 13]; // px tall, picked at random
  const SLIM = 0.6; // width as a fraction of height: a slim diamond

  const reduceMotion = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const visible = new Set();
  const timers = new WeakMap();

  // A random point on the card's border, as left/top within the card.
  function pointOnBorder(w, h) {
    let d = Math.random() * 2 * (w + h); // distance along the perimeter
    if (d < w) return [d, 0];
    d -= w;
    if (d < h) return [w, d];
    d -= h;
    if (d < w) return [w - d, h];
    return [0, h - (d - w)];
  }

  function sparkle(card) {
    const w = card.offsetWidth, h = card.offsetHeight;
    if (!w || !h) return;
    const [x, y] = pointOnBorder(w, h);
    const size = SIZES[Math.floor(Math.random() * SIZES.length)];
    const s = document.createElement("span");
    s.className = "sparkle";
    s.setAttribute("aria-hidden", "true");
    // The border sits 1px outside the padding box the offsets are measured from.
    const width = size * SLIM;
    s.style.left = `${x - 1 - width / 2}px`;
    s.style.top = `${y - 1 - size / 2}px`;
    s.style.width = `${width}px`;
    s.style.height = `${size}px`;
    card.appendChild(s);
    setTimeout(() => s.remove(), LIFE + 100);
  }

  function schedule(card) {
    clearTimeout(timers.get(card));
    if (!visible.has(card) || reduceMotion()) return;
    const wait = MIN_GAP + Math.random() * (MAX_GAP - MIN_GAP);
    timers.set(
      card,
      setTimeout(() => {
        if (!document.hidden) sparkle(card);
        schedule(card);
      }, wait),
    );
  }

  const io = new IntersectionObserver((entries) => {
    for (const e of entries) {
      if (e.isIntersecting) {
        if (!visible.has(e.target)) {
          visible.add(e.target);
          schedule(e.target);
        }
      } else {
        visible.delete(e.target);
        clearTimeout(timers.get(e.target));
      }
    }
  });

  const watched = new WeakSet();
  function scan() {
    document.querySelectorAll("[data-sparkle]").forEach((card) => {
      if (watched.has(card)) return;
      watched.add(card);
      io.observe(card);
    });
  }

  new MutationObserver(scan).observe(document.documentElement, { childList: true, subtree: true });
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", scan);
  else scan();
})();
