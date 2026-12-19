"""Tile-style external link with an icon, title and description.

Not currently used on the page; kept as a reusable component.
"""

import reflex as rx

from portfolio.components.images import protected_image
from portfolio.styles import colors


def button_link(src: str = "", href: str = "", title: str = "", desc: str = "") -> rx.Component:
    return rx.link(
        rx.badge(
            rx.box(
                protected_image(src, object_fit="cover", scale="50%"),
                height="55px",
                width="55px",
                bg="transparent",
            ),
            rx.vstack(
                rx.heading(title, size="2", color=colors.TEXT_STRONG),
                rx.text(desc),
                gap="0",
            ),
            width="200px",
            border_radius="2px",
            border_width="1px",
            border_color=colors.BORDER,
            padding="0px",
            justify_content="flex-start",
            align_items="center",
            bg=colors.RAISED,
            _hover={"bg": colors.HOVER},
        ),
        href=href,
        is_external=True,
    )
