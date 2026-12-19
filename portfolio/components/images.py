"""Image helpers."""

import reflex as rx


def protected_image(src: str, **props) -> rx.Component:
    """Image that can't be dragged or right-clicked (logos, avatars)."""
    return rx.image(
        src=src,
        draggable=False,
        on_context_menu=rx.prevent_default,
        **props,
    )


def thumbnail(src: str, *, wrapped: bool = False) -> rx.Component:
    """50px rounded square image used at the start of entry headers.

    ``wrapped`` puts the image in a fixed, non-shrinking box so it keeps its
    size inside tight flex rows.
    """
    if not wrapped:
        return rx.image(
            src=src,
            border_radius="8px",
            height="50px",
            width="50px",
            object_fit="cover",
        )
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
