"""Image helpers."""

import reflex as rx

from portfolio.styles import colors


def protected_image(src: str, **props) -> rx.Component:
    """Image that can't be dragged or right-clicked (logos, avatars)."""
    return rx.image(
        src=src,
        draggable=False,
        on_context_menu=rx.prevent_default,
        **props,
    )


def _thumbnail_placeholder() -> rx.Component:
    return rx.center(
        rx.icon("building-2", size=22, color=colors.TEXT_SUBTLE),
        height="50px",
        width="50px",
        flex_shrink="0",
        border_radius="8px",
        border_width="1px",
        border_color=colors.BORDER,
        bg=colors.RAISED,
    )


def thumbnail(src: str | None) -> rx.Component:
    """50px rounded square logo at the start of entry headers.

    Sits in a fixed, non-shrinking box so it keeps its size in tight flex rows.
    A missing ``src`` renders a neutral icon tile instead.
    """
    if src is None:
        return _thumbnail_placeholder()
    return rx.box(
        rx.image(
            src=src,
            border_radius="8px",
            height="100%",
            width="100%",
            object_fit="cover",
        ),
        height="50px",
        width="50px",
        flex_shrink="0",
    )


def flex_image(src: str, **props) -> rx.Component:
    """Full-width rounded image inside a ghost card."""
    return rx.card(
        rx.image(
            src=src,
            width="100%",
            object_fit="cover",
            border_radius="6px",
            **props,
        ),
        size="1",
        variant="ghost",
        width="100%",
    )
