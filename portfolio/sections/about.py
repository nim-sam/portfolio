"""About section: a short personal statement."""

import reflex as rx

from portfolio.components.panel import panel
from portfolio.data.about import ABOUT_BLOCKS
from portfolio.data.models import AboutBlock
from portfolio.styles import colors, fonts


def _block(block: AboutBlock) -> rx.Component:
    if block.lead:
        return rx.markdown(block.text, font_family=fonts.DISPLAY)
    return rx.markdown(block.text, font_size="14px", color=colors.TEXT)


def about_section() -> rx.Component:
    return rx.center(
        rx.vstack(
            rx.flex(
                panel(*[_block(b) for b in ABOUT_BLOCKS], border_radius="2px"),
                justify="between",
                flex_wrap="wrap",
                width="100%",
            ),
            width="100%",
        ),
        width="100%",
    )
