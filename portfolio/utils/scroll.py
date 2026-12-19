"""Client-side smooth scrolling (implemented in assets/js/smooth_scroll.js)."""

import reflex as rx

SCRIPT = rx.script(src="/js/smooth_scroll.js")


def scroll_to(anchor: str):
    """Event that smoothly scrolls to the element with id ``anchor``."""
    return rx.call_script(f"window.smoothScrollTo('{anchor}')")


def scroll_to_top():
    """Event that smoothly scrolls back to the top of the page."""
    return rx.call_script("window.smoothScrollTo()")
