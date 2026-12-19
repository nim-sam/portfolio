"""Page shell: navbar, centered content column, footer."""

import reflex as rx

from portfolio.components.spacing import vspace
from portfolio.layout.footer import footer
from portfolio.layout.navbar import navbar


def page_template(content: rx.Component) -> rx.Component:
    return rx.box(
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
        ),
        height="100%",
        width="100%",
    )
