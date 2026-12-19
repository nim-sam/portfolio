"""Site footer: quote, copyright and contact links."""

import reflex as rx

from portfolio.components.images import protected_image
from portfolio.components.links import arrow_link
from portfolio.data import profile
from portfolio.styles import colors


def _signature() -> rx.Component:
    return rx.vstack(
        rx.text(profile.FOOTER_QUOTE, font_size="11px"),
        rx.flex(
            protected_image(profile.LOGO, width="2.25em", height="auto", border_radius="25%"),
            rx.heading(profile.COPYRIGHT, size="2", weight="bold"),
            align="center",
            gap="8px",
            direction="row",
        ),
        width="50%",
        height="100%",
        justify="between",
    )


def _contact() -> rx.Component:
    return rx.vstack(
        rx.heading("Let's Connect", size="4"),
        *[arrow_link(link) for link in profile.CONTACT_LINKS],
        width="20%",
        height="100%",
    )


def footer() -> rx.Component:
    return rx.el.footer(
        rx.container(
            rx.hstack(
                _signature(),
                _contact(),
                justify="between",
                width="100%",
                height="150px",
            ),
        ),
        border_top_width="1px",
        border_top_color=colors.BORDER_SUBTLE,
        width="100%",
    )
