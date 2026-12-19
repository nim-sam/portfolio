"""About section: a short intro, then a sparse gallery of photo stacks and notes."""

import reflex as rx

from portfolio.components.photo_stack import photo_stack
from portfolio.components.note_block import note_block
from portfolio.data.gallery import GALLERY, INTRO
from portfolio.data.models import PhotoStack
from portfolio.styles import colors, fonts


def _intro() -> rx.Component:
    """Same type as the hero's summary line."""
    return rx.text(
        INTRO,
        font_size="16px",
        weight="light",
        font_family=fonts.DISPLAY,
        color=colors.TEXT_MUTED,
        line_height="1.7",
        width="100%",
    )


def _gallery() -> rx.Component:
    return rx.flex(
        *[photo_stack(item) if isinstance(item, PhotoStack) else note_block(item) for item in GALLERY],
        flex_wrap="wrap",
        justify="center",  # a lone item on its own row sits centered
        align="center",  # notes sit vertically centered beside their stack
        column_gap="clamp(48px, 12%, 140px)",  # generous gaps keep it sparse
        row_gap="56px",
        width="100%",
    )


def about_section() -> rx.Component:
    return rx.vstack(
        _intro(),
        _gallery(),
        spacing="0",
        gap="48px",
        padding_top="8px",
        padding_bottom="32px",
        width="100%",
    )
