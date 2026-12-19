"""Shared photo lightbox (assets/js/lightbox.js, styled in assets/styles.css).

Photo stacks and project carousels open their images in it: the photo flies
from its spot on the page to the middle of a blurred screen and back.
"""

import reflex as rx

SCRIPT = rx.script(src="/js/lightbox.js")
