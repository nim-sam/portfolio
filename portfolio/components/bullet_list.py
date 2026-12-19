"""Muted bulleted list used for entry details."""

import reflex as rx

from portfolio.styles import colors


def bullet_list(points: list[str]) -> rx.Component:
    return rx.list.unordered(
        *[
            rx.list.item(
                point,
                weight="light",
                margin_bottom="16px",
                font_size="13px",
                color=colors.TEXT_MUTED,
            )
            for point in points
        ]
    )
