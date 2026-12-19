"""App entry point: builds the Reflex app and registers its pages."""

import reflex as rx

from portfolio.components import carousel, chladni, lightbox, photo_stack
from portfolio.data import profile
from portfolio.pages.index import index
from portfolio.styles.theme import BASE_STYLE, STYLESHEETS, THEME
from portfolio.utils import scroll

app = rx.App(
    stylesheets=STYLESHEETS,
    style=BASE_STYLE,
    theme=THEME,
    head_components=[
        scroll.SCRIPT,
        lightbox.SCRIPT,
        carousel.SCRIPT,
        photo_stack.SCRIPT,
        chladni.SCRIPT,
    ],
)

app.add_page(index(), route="/", title=profile.NAME)
