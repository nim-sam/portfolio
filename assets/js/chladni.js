// Chladni plate background: sand grains on a vibrating square plate that
// covers the whole viewport (centered, so wide screens see its middle band).
//
// The plate's displacement for mode (n, m, s) is
//   f(u, v) = cos(nπu)·cos(mπv) + s·cos(mπu)·cos(nπv)
// Grains drift toward the nodal lines (f = 0) and are jostled in proportion to
// how hard their spot vibrates (|f|), plus a little constant noise. Scrolling
// sweeps the driving frequency up through the modes, blending between them.

(function () {
  // Rising frequency (∝ n² + m²). Only modes where n/gcd and m/gcd differ in
  // parity: the others (e.g. 1,3 or 3,5 or 2,6) always have straight nodal lines
  // across the plate, which dominate the pattern and persist between modes.
  const MODES = [
    [2, 4, -1], [2, 4, 1], [4, 6, -1], [4, 6, 1], [2, 8, 1], [2, 8, -1],
    [4, 8, 1], [4, 8, -1], [6, 8, 1], [6, 8, -1], [4, 10, 1], [4, 10, -1],
    [8, 10, 1],
  ];
  const DENSITY = 1 / 24; // grains per CSS px² of viewport
  const MAX_GRAINS = 40000;
  const DRIFT = 0.9; // px per frame pull toward the nodal lines
  const SHAKE = 2.2; // px per frame jostle at a full antinode
  const NOISE = 0.4; // px per frame jostle everywhere, so lines never freeze
  // Grains on a line slide along it at random (not across it), spreading the
  // sand evenly so lines stay continuous instead of collecting in clumps.
  const SLIDE = 1.6; // px per frame
  // Fraction of grains re-dropped at random each frame. They fall onto the
  // nearest line, so piles left over from earlier patterns slowly dissolve.
  const RESPAWN = 0.001;
  const EASE = 0.04; // how quickly the frequency follows the scroll
  const GRAIN_ALPHA = 34; // opacity one grain adds to its pixel (of 255)
  const MAX_ALPHA = 105; // where piled-up grains stop getting brighter

  const PI = Math.PI;
  let canvas, ctx, w = 0, h = 0, plate, ox, oy, xs, ys, count = 0;
  let image, pixels, rgb = 0x7b7b7b; // pixel buffer (ABGR words) and grain colour

  // cos via a lookup table: the sim needs up to 16 trig values per grain per frame.
  const TABLE = 8192, MASK = TABLE - 1, SCALE = TABLE / (2 * Math.PI);
  const COS = new Float32Array(TABLE).map((_, i) => Math.cos(i / SCALE));
  const OFFSET = 64 * TABLE; // keeps indices positive for slightly negative angles
  const cos = (x) => COS[((x * SCALE + OFFSET) | 0) & MASK];
  const sin = (x) => COS[((x * SCALE - TABLE / 4 + OFFSET) | 0) & MASK];
  let phase = 0; // continuous position in MODES, driven by scroll

  const reduceMotion = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Field value and gradient (in plate units) for one mode at (u, v) in [0, 1].
  function mode([n, m, s], u, v, out, k) {
    const a = n * PI, b = m * PI;
    const cnu = cos(a * u), cmv = cos(b * v), cmu = cos(b * u), cnv = cos(a * v);
    const snu = sin(a * u), smv = sin(b * v), smu = sin(b * u), snv = sin(a * v);
    out[0] += k * (cnu * cmv + s * cmu * cnv);
    out[1] += k * (-a * snu * cmv - s * b * smu * cnv);
    out[2] += k * (-b * cnu * smv - s * a * cmu * snv);
  }

  // Resolve the theme's gray (whatever colour syntax it uses) to packed RGB.
  function readColor() {
    const root = document.querySelector(".radix-themes") || document.documentElement;
    const probe = document.createElement("canvas").getContext("2d");
    probe.fillStyle = getComputedStyle(root).getPropertyValue("--gray-10").trim() || "#7b7b7b";
    probe.fillRect(0, 0, 1, 1);
    const [r, g, b] = probe.getImageData(0, 0, 1, 1).data;
    rgb = (b << 16) | (g << 8) | r; // little-endian ABGR word, alpha added per pixel
  }

  function scrollTarget() {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const p = max > 0 ? Math.min(Math.max(window.scrollY / max, 0), 1) : 0;
    return p * (MODES.length - 1);
  }

  function resize() {
    const nw = window.innerWidth, nh = window.innerHeight;
    if (nw === w && nh === h) return;
    const sx = w ? nw / w : 1, sy = h ? nh / h : 1;
    w = nw;
    h = nh;
    // One canvas pixel per CSS pixel: a grain is one pixel of sand.
    canvas.width = w;
    canvas.height = h;
    image = ctx.createImageData(w, h);
    pixels = new Uint32Array(image.data.buffer);
    plate = Math.max(w, h);
    ox = (w - plate) / 2;
    oy = (h - plate) / 2;
    const total = Math.min(Math.round(w * h * DENSITY), MAX_GRAINS);
    const nx = new Float32Array(total), ny = new Float32Array(total);
    for (let i = 0; i < total; i++) {
      // Keep existing grains (rescaled) so a resize doesn't reset the pattern.
      nx[i] = i < count ? xs[i] * sx : Math.random() * w;
      ny[i] = i < count ? ys[i] * sy : Math.random() * h;
    }
    xs = nx;
    ys = ny;
    count = total;
  }

  const field = new Float64Array(3);

  function step() {
    const i0 = Math.floor(phase);
    const i1 = Math.min(i0 + 1, MODES.length - 1);
    let t = phase - i0;
    t = t * t * (3 - 2 * t); // smoothstep between neighbouring modes
    const a = MODES[i0], b = MODES[i1];
    const inv = 1 / plate;

    for (let i = 0; i < count; i++) {
      const u = (xs[i] - ox) * inv, v = (ys[i] - oy) * inv;
      field[0] = field[1] = field[2] = 0;
      mode(a, u, v, field, 1 - t);
      if (t > 0.001) mode(b, u, v, field, t);
      const f = field[0];
      // Gradient descent on f², capped so grains glide rather than teleport.
      const g = Math.hypot(field[1], field[2]) || 1;
      const pull = (-DRIFT * Math.sign(f) * Math.min(Math.abs(f) * 4, 1)) / g;
      const shake = Math.min(Math.abs(f) * 0.5, 1); // 0 on a line, 1 at an antinode
      const jolt = SHAKE * shake + NOISE;
      // Along the line = perpendicular to the gradient; strongest on the line.
      const slide = (Math.random() - 0.5) * 2 * SLIDE * (1 - shake) / g;
      let x = xs[i] + pull * field[1] - slide * field[2] + (Math.random() - 0.5) * 2 * jolt;
      let y = ys[i] + pull * field[2] + slide * field[1] + (Math.random() - 0.5) * 2 * jolt;
      if (Math.random() < RESPAWN) {
        x = Math.random() * w;
        y = Math.random() * h;
      }
      // Grains bounce off the screen edges.
      if (x < 0) x = -x; else if (x >= w) x = 2 * w - x - 1;
      if (y < 0) y = -y; else if (y >= h) y = 2 * h - y - 1;
      xs[i] = x;
      ys[i] = y;
    }
  }

  // Grains add up: where sand piles onto a nodal line, the line gets brighter.
  function draw() {
    pixels.fill(0);
    for (let i = 0; i < count; i++) {
      const p = (ys[i] | 0) * w + (xs[i] | 0);
      const a = Math.min((pixels[p] >>> 24) + GRAIN_ALPHA, MAX_ALPHA);
      pixels[p] = (a << 24) | rgb;
    }
    ctx.putImageData(image, 0, 0);
  }

  function frame() {
    phase += (scrollTarget() - phase) * EASE;
    step();
    draw();
    requestAnimationFrame(frame);
  }

  // Reduced motion: no animation, just draw the settled pattern.
  function settle() {
    phase = Math.round(scrollTarget());
    for (let k = 0; k < 160; k++) step();
    draw();
  }

  function start(el) {
    canvas = el;
    ctx = canvas.getContext("2d");
    w = h = count = 0;
    readColor();
    resize();
    phase = scrollTarget();
    window.addEventListener("resize", () => {
      resize();
      if (reduceMotion()) settle();
    });

    if (reduceMotion()) {
      settle();
      window.addEventListener("scroll", settle, { passive: true });
    } else {
      requestAnimationFrame(frame);
    }
  }

  // The canvas is rendered by React after load, so wait for it.
  function scan() {
    const el = document.getElementById("chladni");
    if (el && el !== canvas) start(el);
  }
  new MutationObserver(scan).observe(document.documentElement, { childList: true, subtree: true });
  scan();
})();
