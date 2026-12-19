"""Page shell: navbar, centered content column, footer."""

import reflex as rx

from portfolio.components.chladni import chladni_background
from portfolio.components.spacing import vspace
from portfolio.layout.footer import footer
from portfolio.layout.navbar import navbar


def page_template(content: rx.Component) -> rx.Component:
    return rx.box(
        chladni_background(),
        navbar(),
        rx.vstack(
            rx.box(height="5em"),  # clears the fixed navbar
            rx.center(
                rx.flex(content, direction="column", align="center", width="100%"),
                width="100%",
            ),
            vspace("10em"),
            rx.center(footer(), width="100%"),
            width="100%",
            position="relative",
            z_index="1",  # above the background canvas
        ),
        height="100%",
        width="100%",
        overflow_x="clip",  # full-width layers (the hero's charms) never add a sideways scroll
    )
