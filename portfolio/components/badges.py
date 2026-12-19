"""Small rounded pill badges."""

import reflex as rx
from portfolio.styles import colors


def skill_badge(skill: str) -> rx.Component:
    """Compact tag naming a technology."""
    return rx.badge(
        rx.text(skill, weight="regular", color_scheme="gray", size="1"),
        radius="none",
    )


def icon_badge(icon: str, label: str) -> rx.Component:
    """Soft gray pill with a leading icon, e.g. location or school."""
    return rx.badge(
        rx.flex(
            rx.icon(icon, scale="80%"),
            rx.text(label),
            align="center",
            gap="6px",
            margin="1",
        ),
        radius="none",
        variant="soft",
        color_scheme="gray",
        border_width="1px",
        border_color=colors.BORDER,

    )
