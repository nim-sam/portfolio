"""Bordered content panel, the site's basic "card" surface."""

import reflex as rx

from portfolio.styles import colors


def panel(
    *children, padding: str = "40px", border_color: str = colors.BORDER, **props
) -> rx.Component:
    """Vertical stack with the standard border and panel background."""
    return rx.vstack(
        *children,
        border_width="1px",
        border_color=border_color,
        padding=padding,
        bg=colors.PANEL,
        **props,
    )


def entry_card(*children, **props) -> rx.Component:
    """Full-width, compact panel that holds one entry (job, project, education)."""
    return panel(*children, padding="16px", width="100%", **props)
