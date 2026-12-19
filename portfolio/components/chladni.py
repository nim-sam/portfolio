"""Full-viewport Chladni plate behind the page; scrolling changes its frequency.

The simulation runs entirely in the browser (assets/js/chladni.js).
"""

import reflex as rx

SCRIPT = rx.script(src="/js/chladni.js")

# The sand fades toward the middle of the screen, where the content is read,
# but never fully: it bottoms out at this opacity in the centre.
CENTER_OPACITY = 0.25


def _focus_mask() -> str:
    """Radial mask easing from CENTER_OPACITY in the middle to full at the edges."""
    stops = []
    for at in (0, 20, 40, 60, 80, 100):
        t = at / 100
        eased = t * t * (3 - 2 * t)  # smoothstep, so there's no visible ring
        alpha = CENTER_OPACITY + (1 - CENTER_OPACITY) * eased
        stops.append(f"rgba(0, 0, 0, {alpha:.3f}) {at}%")
    return f"radial-gradient(ellipse 75% 70% at 50% 50%, {', '.join(stops)})"


def chladni_background() -> rx.Component:
    return rx.el.canvas(
        id="chladni",
        aria_hidden="true",
        position="fixed",
        inset="0",
        width="100vw",
        height="100vh",
        z_index="0",
        pointer_events="none",
        style={"mask-image": _focus_mask(), "-webkit-mask-image": _focus_mask()},
    )
