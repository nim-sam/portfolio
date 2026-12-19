// Photo stacks.
//   * Deck: the counter button under a stack throws the top print aside, then
//     slides it back in at the bottom.
//   * Lightbox (assets/js/lightbox.js): clicking a stack picks its top print
//     up off the deck. Browsing moves through the stack, and closing puts the
//     print being viewed back on top of the deck.

(function () {
  const OFFSET = 7; // px between layered prints
  const VISIBLE = 3; // prints deeper than this fade out
  const FLY_MS = 320;
  const CARD_RADIUS = 8; // px, matches PHOTO_RADIUS in photo_stack.py

  const reduceMotion = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const cardsOf = (stack) => Array.from(stack.querySelectorAll("[data-card]"));

  // ---------------------------------------------------------------- deck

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

  // Put card ``cardIndex`` on top, keeping the deck's cyclic order.
  function bringToTop(stack, cardIndex) {
    while (stack._order[0] !== cardIndex) stack._order.push(stack._order.shift());
    layout(stack);
  }

  // ------------------------------------------------------------ lightbox

  // Where a deck card sits on screen, ignoring its deck transforms (as the top
  // card it isn't offset, only tilted by its own rotation).
  function cardPlace(card) {
    const r = card.offsetParent.getBoundingClientRect();
    return {
      cx: r.left + card.offsetLeft + card.offsetWidth / 2,
      cy: r.top + card.offsetTop + card.offsetHeight / 2,
      w: card.offsetWidth,
      h: card.offsetHeight,
      rot: Number(card.dataset.rot) || 0,
      radius: CARD_RADIUS,
    };
  }

  // Browse the deck from its top print; closing leaves the last viewed on top.
  function open(stack) {
    const cards = cardsOf(stack);
    const order = stack._order.slice(); // deck order when opened
    const card = (i) => cards[order[i]];
    window.Lightbox.open({
      count: cards.length,
      start: 0,
      item: (i) => {
        const img = card(i).querySelector("img");
        return { src: img.getAttribute("src"), alt: img.alt, label: `${order[i] + 1}/${cards.length}` };
      },
      element: card,
      place: (i) => cardPlace(card(i)),
      reveal: (i) => bringToTop(stack, order[i]),
    });
  }

  // ---------------------------------------------------------------- init

  function init(stack) {
    if (stack._order) return;
    stack._order = cardsOf(stack).map((_, i) => i);
    layout(stack);
    stack.addEventListener("click", () => open(stack));
    stack.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        open(stack);
      }
    });
    const nextButton = stack.parentElement.querySelector("[data-stack-next]");
    if (nextButton) nextButton.addEventListener("click", () => next(stack));
  }

  // Stacks are rendered by React after load, so pick them up as they appear.
  const scan = () => document.querySelectorAll("[data-photo-stack]").forEach(init);
  new MutationObserver(scan).observe(document.documentElement, { childList: true, subtree: true });
  scan();
})();
