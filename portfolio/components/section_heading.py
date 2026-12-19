"""Section title with an anchor id and a divider underneath."""

import reflex as rx

from portfolio.data.models import NavItem
from portfolio.styles import colors, fonts
from portfolio.styles.theme import NAVBAR_OFFSET


def section_heading(item: NavItem) -> rx.Component:
    return rx.box(
        rx.heading(
            item.label,
            color=colors.TEXT_DIM,
            weight="bold",
            size="3",
            id=item.anchor,
            scroll_margin_top=NAVBAR_OFFSET,
            margin_top="2em",
            font_family=fonts.DISPLAY,
        ),
        rx.divider(),
        width="100%",
    )
