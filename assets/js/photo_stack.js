// Photo stacks: clicking a stack throws the top print aside, then slides it
// back in at the bottom of the deck. Works on click, tap, Enter and Space.

(function () {
  const OFFSET = 7; // px between layered prints
  const VISIBLE = 3; // prints deeper than this fade out
  const FLY_MS = 320;

  const reduceMotion = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const cardsOf = (stack) => Array.from(stack.querySelectorAll("[data-card]"));

  function layout(stack) {
    const cards = cardsOf(stack);
    stack._order.forEach((cardIndex, pos) => {
      const card = cards[cardIndex];
      card.toggleAttribute("data-top", pos === 0);
      card.style.zIndex = String(cards.length - pos);
      card.style.opacity = pos < VISIBLE ? "1" : "0";
      card.style.transform =
        `translate(${pos * OFFSET}px, ${pos * OFFSET}px) rotate(${card.dataset.rot}deg)`;
    });
    const count = stack.parentElement.querySelector("[data-stack-count]");
    if (count) count.textContent = `${stack._order[0] + 1}/${cards.length}`;
  }

  function next(stack) {
    const cards = cardsOf(stack);
    if (cards.length < 2) return;
    if (stack._busy) {
      stack._queued = (stack._queued || 0) + 1; // don't drop clicks mid-animation
      return;
    }
    const top = cards[stack._order[0]];
    const sendToBack = () => {
      stack._order.push(stack._order.shift());
      top.style.zIndex = "0"; // slide back in underneath the others
      layout(stack);
    };
    if (reduceMotion()) return sendToBack();

    stack._busy = true;
    top.style.transform = `translate(65%, -12%) rotate(${Number(top.dataset.rot) + 14}deg)`;
    setTimeout(() => {
      sendToBack();
      setTimeout(() => {
        stack._busy = false;
        if (stack._queued) {
          stack._queued -= 1;
          next(stack);
        }
      }, FLY_MS);
    }, FLY_MS);
  }

  function init(stack) {
    if (stack._order) return;
    stack._order = cardsOf(stack).map((_, i) => i);
    layout(stack);
    stack.addEventListener("click", () => next(stack));
    stack.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        next(stack);
      }
    });
  }

  // Stacks are rendered by React after load, so pick them up as they appear.
  const scan = () => document.querySelectorAll("[data-photo-stack]").forEach(init);
  new MutationObserver(scan).observe(document.documentElement, { childList: true, subtree: true });
  scan();
})();
