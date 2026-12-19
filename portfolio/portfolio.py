"""App entry point: builds the Reflex app and registers its pages."""

import reflex as rx

from portfolio.components import carousel, chladni, lightbox, photo_stack, sparkle
from portfolio.data import profile
from portfolio.pages.index import index
from portfolio.styles.theme import BASE_STYLE, FORCE_DARK_SCRIPT, STYLESHEETS, THEME
from portfolio.utils import scroll

app = rx.App(
    stylesheets=STYLESHEETS,
    style=BASE_STYLE,
    theme=THEME,
    head_components=[
        FORCE_DARK_SCRIPT,  # first, before Reflex picks the color mode
        scroll.SCRIPT,
        lightbox.SCRIPT,
        carousel.SCRIPT,
        photo_stack.SCRIPT,
        chladni.SCRIPT,
        sparkle.SCRIPT,
    ],
)

app.add_page(index(), route="/", title=profile.NAME)
