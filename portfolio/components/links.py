"""Link variants shared across the site."""

import reflex as rx

from portfolio.data.models import Link, NavItem
from portfolio.styles import colors, fonts
from portfolio.utils.scroll import scroll_to


def inline_link(link: Link, label: str | None = None) -> rx.Component:
    """Underlined link with an arrow, meant to sit inside a sentence."""
    return rx.link(
        rx.flex(
            label or link.label,
            rx.icon("arrow_up_right", size=14),
            display="inline-flex",
            align="center",
            gap="1",
        ),
        href=link.href,
        color=colors.TEXT,
        underline="always",
        is_external=link.external,
    )


def arrow_link(link: Link) -> rx.Component:
    """Heading-sized standalone link with an arrow (e.g. footer contact list).

    Always opens in a new tab, regardless of ``link.external``.
    """
    return rx.link(
        rx.hstack(
            rx.heading(link.label, size="3"),
            rx.icon("arrow_up_right", stroke_width=2, size=16),
        ),
        href=link.href,
        underline="none",
        is_external=True,
    )


def resume_nav_link(label: str, href: str) -> rx.Component:
    """Navbar link styled like the section links, with a small arrow since it
    opens the resume PDF in a new tab instead of scrolling."""
    return rx.link(
        rx.flex(
            rx.text(label, size="2", weight="light", font_family=fonts.DISPLAY),
            rx.icon("arrow_up_right", size=13, stroke_width=1.5),
            align="center",
            gap="2px",
        ),
        href=href,
        is_external=True,
    )


def nav_link(item: NavItem) -> rx.Component:
    """Small mono text link used in the desktop navbar; smooth-scrolls to its section."""
    return rx.link(
        rx.text(item.label, size="2", weight="light", font_family=fonts.DISPLAY),
        href=item.href,  # keeps middle-click / copy-link working
        on_click=[rx.prevent_default, scroll_to(item.anchor)],
    )
