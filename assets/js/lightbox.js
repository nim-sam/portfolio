// Shared lightbox: picks a photo up from wherever it sits on the page, flies it
// to the middle of the screen over a blurred backdrop, and tilts it in 3D as if
// the cursor were pressing down on it. Closing flies it back to its spot.
//
// Used by photo stacks and project carousels through
//   window.Lightbox.open(source)
// where ``source`` describes the photos being browsed:
//   count            number of photos
//   start            index to open at
//   item(i)          -> { src, alt, label? }   label defaults to "i+1/count"
//   element(i)       -> the on-page element showing photo i (hidden while lifted)
//   place(i)         -> { cx, cy, w, h, rot?, radius?, fit? } where it sits on
//                       screen, untransformed; fit "cover" (cropped, default) or
//                       "contain" (whole photo shown)
//   reveal?(i)       make photo i's element ready to receive it back (e.g.
//                    reorder a deck, scroll a carousel) before it flies home
//   onClose?(i)      after it has landed

(function () {
  const TILT = 9; // max degrees the print tilts under the cursor
  const PICK_MS = 550; // keep in sync with --lightbox-duration in styles.css
  const PICK_EASE = "cubic-bezier(0.65, 0, 0.35, 1)"; // the site's ease-in-out
  const PHOTO_RADIUS = 10; // px, the print while open
  const SWAP_MS = 420; // sliding from one photo to the next

  const reduceMotion = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  let box, frame, photo, img, shade, caption, counter, prevBtn, nextBtn, closeBtn;
  let source = null; // the source being browsed while open
  let index = 0;
  let returnFocus = null;
  let settled = false; // true once the print has landed (tilt allowed)
  let lifted = null; // the page element currently picked up (hidden)
  let timer = 0;

  function icon(path) {
    return `<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor"
      stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${path}</svg>`;
  }

  function build() {
    box = document.createElement("div");
    box.className = "lightbox";
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-modal", "true");
    box.innerHTML = `
      <button type="button" class="lightbox-btn lightbox-close" aria-label="Close">${icon('<path d="M18 6 6 18M6 6l12 12"/>')}</button>
      <button type="button" class="lightbox-btn lightbox-prev" aria-label="Previous photo">${icon('<path d="m15 18-6-6 6-6"/>')}</button>
      <figure class="lightbox-figure">
        <div class="lightbox-frame">
          <div class="lightbox-photo"><img alt=""><div class="lightbox-shade"></div></div>
        </div>
        <figcaption><span class="lightbox-caption"></span><span class="lightbox-count"></span></figcaption>
      </figure>
      <button type="button" class="lightbox-btn lightbox-next" aria-label="Next photo">${icon('<path d="m9 18 6-6-6-6"/>')}</button>`;
    frame = box.querySelector(".lightbox-frame");
    photo = box.querySelector(".lightbox-photo");
    img = photo.querySelector("img");
    shade = box.querySelector(".lightbox-shade");
    caption = box.querySelector(".lightbox-caption");
    counter = box.querySelector(".lightbox-count");
    prevBtn = box.querySelector(".lightbox-prev");
    nextBtn = box.querySelector(".lightbox-next");
    closeBtn = box.querySelector(".lightbox-close");

    // Inside the themed root, so the Radix colour variables apply.
    (document.querySelector(".radix-themes") || document.body).appendChild(box);

    box.addEventListener("click", (e) => {
      if (e.target === box) close(); // the blurred backdrop
    });
    closeBtn.addEventListener("click", close);
    prevBtn.addEventListener("click", () => step(-1));
    nextBtn.addEventListener("click", () => step(1));
    photo.addEventListener("click", () => step(1));
    frame.addEventListener("pointermove", press);
    frame.addEventListener("pointerleave", release);
    box.addEventListener("keydown", (e) => {
      if (e.key === "Escape") close();
      else if (e.key === "ArrowRight") step(1);
      else if (e.key === "ArrowLeft") step(-1);
      else if (e.key === "Tab") trapFocus(e);
    });
  }

  function trapFocus(e) {
    const focusable = [closeBtn, prevBtn, nextBtn].filter((b) => !b.hidden);
    const i = focusable.indexOf(document.activeElement);
    const to = e.shiftKey ? (i <= 0 ? focusable.length - 1 : i - 1) : (i + 1) % focusable.length;
    focusable[to].focus();
    e.preventDefault();
  }

  // Tilt away from the cursor, as if it were pressing the print down there.
  function press(e) {
    if (!settled || reduceMotion() || e.pointerType === "touch") return;
    const r = frame.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width; // 0..1
    const y = (e.clientY - r.top) / r.height;
    const dx = Math.max(-1, Math.min(1, x * 2 - 1));
    const dy = Math.max(-1, Math.min(1, y * 2 - 1));
    photo.style.transition = "transform 0.12s ease-out";
    photo.style.transform =
      `rotateX(${(-dy * TILT).toFixed(2)}deg) rotateY(${(dx * TILT).toFixed(2)}deg) scale(0.985)`;
    shade.style.opacity = "1";
    shade.style.background =
      `radial-gradient(circle at ${(x * 100).toFixed(1)}% ${(y * 100).toFixed(1)}%, rgba(0,0,0,0.22), transparent 60%)`;
  }

  function release() {
    if (!settled) return;
    photo.style.transition = `transform 0.5s ${PICK_EASE}`;
    photo.style.transform = "";
    shade.style.opacity = "0";
  }

  function show() {
    const it = source.item(index);
    img.src = it.src;
    img.alt = it.alt || "";
    caption.textContent = it.alt || "";
    const many = source.count > 1;
    counter.textContent = many ? it.label || `${index + 1}/${source.count}` : "";
    prevBtn.hidden = nextBtn.hidden = !many;
    // Decode the neighbours ahead of time so sliding to them starts at once.
    if (many) {
      for (const d of [1, -1]) {
        const pre = new Image();
        pre.src = source.item((index + d + source.count) % source.count).src;
        pre.decode().catch(() => {});
      }
    }
  }

  // Slide to the next/previous photo: the current one glides out one way while
  // the new one slides in from the other side.
  async function step(dir) {
    if (!source || source.count < 2) return;
    index = (index + dir + source.count) % source.count;
    if (reduceMotion()) return show();

    const distance = Math.min(260, window.innerWidth * 0.3);
    const ease = `${SWAP_MS}ms ${PICK_EASE}`;

    // A snapshot of the outgoing photo, pinned where it is, slides away.
    const r = photo.getBoundingClientRect();
    const ghost = photo.cloneNode(true);
    ghost.classList.add("lightbox-ghost");
    Object.assign(ghost.style, {
      position: "fixed",
      left: `${r.left}px`,
      top: `${r.top}px`,
      width: `${r.width}px`,
      height: `${r.height}px`,
      margin: "0",
      transform: photo.style.transform || "none",
      transition: `transform ${ease}, opacity ${ease}`,
      pointerEvents: "none",
    });
    box.appendChild(ghost);

    settled = false;
    shade.style.opacity = "0";
    show();
    if (!img.complete) await img.decode().catch(() => {});

    // The incoming photo starts off to the side and slides into place.
    photo.style.transition = "none";
    photo.style.transform = `translateX(${dir * distance}px)`;
    photo.style.opacity = "0";
    void photo.offsetWidth;
    photo.style.transition = `transform ${ease}, opacity ${ease}`;
    photo.style.transform = "none";
    photo.style.opacity = "1";
    ghost.style.transform = `translateX(${-dir * distance}px)`;
    ghost.style.opacity = "0";

    // Clean up when each slide really ends (they can start a frame or two
    // late); the timeouts are only safety nets.
    const once = (el, fn) => {
      let done = false;
      const run = () => {
        if (done) return;
        done = true;
        el.removeEventListener("transitionend", onEnd);
        fn();
      };
      const onEnd = (e) => {
        if (e.target === el && e.propertyName === "transform") run();
      };
      el.addEventListener("transitionend", onEnd);
      setTimeout(run, SWAP_MS + 400);
    };
    once(ghost, () => ghost.remove());
    const token = (step.token = (step.token || 0) + 1);
    once(photo, () => {
      if (token !== step.token || !source) return; // superseded by another step
      photo.style.transition = "";
      settled = true; // tilting allowed again
    });
  }

  // Transform + clip that make the open print look exactly like it does on
  // the page: same spot, size, tilt, crop and corners.
  function asPlaced(p) {
    photo.style.transform = "none";
    const t = photo.getBoundingClientRect(); // the print's resting place
    let s, ix = 0, iy = 0;
    if (p.fit === "contain") {
      s = Math.min(p.w / t.width, p.h / t.height);
    } else if (t.width / t.height > p.w / p.h) {
      // Crop the full photo to the element's shape, then scale that crop to fit.
      s = p.h / t.height;
      ix = (t.width - (t.height * p.w) / p.h) / 2;
    } else {
      s = p.w / t.width;
      iy = (t.height - (t.width * p.h) / p.w) / 2;
    }
    const dx = p.cx - (t.left + t.width / 2);
    const dy = p.cy - (t.top + t.height / 2);
    return {
      transform: `translate(${dx}px, ${dy}px) rotate(${p.rot || 0}deg) scale(${s})`,
      clip: `inset(${iy}px ${ix}px round ${(p.radius ?? 8) / s}px)`,
    };
  }

  const resting = () => ({ transform: "none", clip: `inset(0px 0px round ${PHOTO_RADIUS}px)` });

  function animate(from, to, done) {
    photo.style.transition = "none";
    photo.style.transform = from.transform;
    photo.style.clipPath = from.clip;
    void photo.offsetWidth; // commit the start frame
    photo.style.transition = `transform ${PICK_MS}ms ${PICK_EASE}, clip-path ${PICK_MS}ms ${PICK_EASE}`;
    photo.style.transform = to.transform;
    photo.style.clipPath = to.clip;
    // Finish when the transition really ends (it can start a frame or two
    // late); the timeout is only a safety net.
    clearTimeout(timer);
    photo.removeEventListener("transitionend", photo._onEnd);
    const finish = () => {
      clearTimeout(timer);
      photo.removeEventListener("transitionend", photo._onEnd);
      done();
    };
    photo._onEnd = (e) => {
      if (e.target === photo && e.propertyName === "transform") finish();
    };
    photo.addEventListener("transitionend", photo._onEnd);
    timer = setTimeout(finish, PICK_MS + 400);
  }

  function lift(el) {
    if (lifted && lifted !== el) lifted.style.visibility = "";
    lifted = el;
    if (el) el.style.visibility = "hidden"; // leave a gap where it was
  }

  async function open(src) {
    if (source) return;
    if (!box) build();
    box.classList.remove("closing");
    source = src;
    index = src.start || 0;
    photo.style.opacity = "1";
    returnFocus = document.activeElement;
    settled = false;
    shade.style.opacity = "0";
    show();
    if (!img.complete) await img.decode().catch(() => {});

    document.documentElement.style.overflow = "hidden"; // freeze the page behind
    box.classList.add("open");
    closeBtn.focus({ preventScroll: true });

    if (reduceMotion()) {
      photo.style.transform = "none";
      photo.style.clipPath = "";
      settled = true;
      return;
    }
    const from = asPlaced(src.place(index));
    lift(src.element(index));
    animate(from, resting(), () => {
      photo.style.transition = "";
      settled = true;
    });
  }

  function close() {
    if (!source) return;
    const src = source, i = index;
    source = null;
    box.querySelectorAll(".lightbox-ghost").forEach((g) => g.remove());
    photo.style.opacity = "1";
    settled = false;
    if (src.reveal) src.reveal(i);
    shade.style.opacity = "0";
    box.classList.remove("open");
    box.classList.add("closing"); // stays visible until the print has landed
    document.documentElement.style.overflow = "";
    if (returnFocus && returnFocus.focus) returnFocus.focus({ preventScroll: true });

    const landed = () => {
      box.classList.remove("closing");
      lift(null);
      photo.style.transition = "none";
      photo.style.transform = "none";
      if (src.onClose) src.onClose(i);
    };
    if (reduceMotion()) return landed();
    // Fly the photo being viewed back to its spot on the page.
    const from = { transform: getComputedStyle(photo).transform, clip: resting().clip };
    const to = asPlaced(src.place(i));
    lift(src.element(i));
    animate(from, to, landed);
  }

  window.Lightbox = { open, close };
})();
