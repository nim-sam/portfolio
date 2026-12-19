"""Bordered content panel, the site's basic "card" surface."""

import reflex as rx

from portfolio.styles import colors


def panel(*children, padding: str = "40px", **props) -> rx.Component:
    """Vertical stack with the standard border and panel background."""
    return rx.vstack(
        *children,
        border_width="1px",
        border_color=colors.BORDER,
        padding=padding,
        bg=colors.PANEL,
        **props,
    )
