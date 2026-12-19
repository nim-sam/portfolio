"""About section: a sparse gallery of photo stacks."""

import reflex as rx

from portfolio.components.photo_stack import photo_stack
from portfolio.data.gallery import GALLERY


def about_section() -> rx.Component:
    return rx.flex(
        *[photo_stack(stack) for stack in GALLERY],
        flex_wrap="wrap",
        justify="center",  # a lone stack on its own row sits centered
        align="start",
        column_gap="clamp(48px, 12%, 140px)",  # generous gaps keep it sparse
        row_gap="56px",
        padding_y="32px",
        width="100%",
    )
