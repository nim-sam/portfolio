"""Small rounded pill badges."""

import reflex as rx
from portfolio.styles import colors


def skill_badge(skill: str) -> rx.Component:
    """Compact tag naming a technology."""
    return rx.badge(
        rx.text(skill, weight="regular", color_scheme="gray", size="1"),
        radius="none",
    )


def featured_badge() -> rx.Component:
    """Marks a project as featured: a pin and italic "Featured", underlined.

    The underline is a bottom border on the whole group, so it runs under the
    pin icon as well (a text underline would skip it).
    """
    return rx.flex(
        # Slanted to lean with the italic text (icons have no italic form).
        rx.icon("pin", size=11, stroke_width=ICON_BADGE_STROKE, transform="skewX(-10deg)"),
        rx.text("Featured", weight="regular", size="1", font_style="italic"),
        align="center",
        gap="4px",
        padding_bottom="1px",
        border_bottom=f"1px solid {colors.TEXT_SUBTLE}",
        color=colors.TEXT_MUTED,
        line_height="1",
    )


ICON_BADGE_WEIGHT = "300"  # light; Radix badges default to medium (500)
ICON_BADGE_STROKE = 1.5  # icon line width; lucide's default is 2


def icon_badge(icon: str, label: str) -> rx.Component:
    """Soft gray pill with a leading icon, e.g. location or school."""
    return rx.badge(
        rx.flex(
            rx.icon(icon, scale="80%", stroke_width=ICON_BADGE_STROKE),
            rx.text(label, font_weight=ICON_BADGE_WEIGHT),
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
