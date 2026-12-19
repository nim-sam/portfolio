"""Full-height landing block: name, tagline, badges and contact blurb, with
charms scattered around it like objects on a desk."""

import reflex as rx

from portfolio.components.badges import icon_badge
from portfolio.components.desk import desk
from portfolio.components.images import protected_image
from portfolio.components.links import inline_link
from portfolio.components.panel import panel
from portfolio.components.spacing import vspace
from portfolio.data import profile
from portfolio.data.charms import CHARMS
from portfolio.styles import colors, fonts


def _title() -> rx.Component:
    return rx.hstack(
        protected_image(profile.LOGO, width="8em"),
        rx.vstack(
            rx.heading(profile.NAME, size="9", font_family=fonts.DISPLAY),
            rx.text(profile.TAGLINE, color=colors.TEXT_SUBTLE),
        ),
        align="end",
    )


def _contact_blurb() -> rx.Component:
    return rx.text(
        "Let's connect on  ",
        inline_link(profile.LINKEDIN),
        "! You check out my work on ",
        inline_link(profile.GITHUB),
        ". ",
        "For inquiries, ",
        inline_link(profile.EMAIL, label="email"),
        " me.",
        font_family=fonts.DISPLAY,
        font_size="14px",
        direction="column",
        color=colors.TEXT_MUTED,
    )


def _intro_card() -> rx.Component:
    return panel(
        rx.flex(
            icon_badge("graduation_cap", profile.PROGRAM_BADGE),
            icon_badge("map_pin", profile.LOCATION),
            gap="8px",
            flex_wrap="wrap",
        ),
        vspace("1px"),
        #rx.divider(),
        rx.text(
            profile.SUMMARY,
            width="100%",
            font_size="16px",
            weight="light",
            font_family=fonts.DISPLAY,
            color=colors.TEXT_MUTED,
        ),
        vspace("1px"),
        _contact_blurb(),
        width="100%",
    )


def hero_section() -> rx.Component:
    return rx.vstack(
        desk(CHARMS),
        rx.center(
            rx.vstack(
                _title(),
                vspace("1px"),
                rx.vstack(),
                _intro_card(),
                vspace("1em"),
                vspace("1em"),
                rx.vstack(
                    rx.icon("chevrons_down", justify="start"),
                    width="100%",
                    align="center",
                ),
                width="100%",
            ),
            height="90vh",
            width="100%",
            position="relative",
            z_index="1",  # above the charms
        ),
        position="relative",  # the charm layer spans the hero
        width="100%",
    )
