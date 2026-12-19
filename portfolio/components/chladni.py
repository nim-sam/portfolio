"""Full-viewport Chladni plate behind the page; scrolling changes its frequency.

The simulation runs entirely in the browser (assets/js/chladni.js).
"""

import reflex as rx

SCRIPT = rx.script(src="/js/chladni.js")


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
    )
