"""About section: a short intro, then a sparse gallery of photo stacks and notes."""

import reflex as rx

from portfolio.components.photo_stack import photo_stack
from portfolio.components.note_block import note_block
from portfolio.data.gallery import GALLERY, INTRO
from portfolio.data.models import Note, PhotoStack
from portfolio.styles import colors, fonts


def _intro() -> rx.Component:
    """One paragraph per INTRO entry, in the same type as the hero's summary line."""
    return rx.vstack(
        *[
            rx.text(
                paragraph,
                font_size="16px",
                weight="light",
                font_family=fonts.DISPLAY,
                color=colors.TEXT_MUTED,
                line_height="1.7",
                width="100%",
            )
            for paragraph in INTRO
        ],
        spacing="0",
        gap="1em",  # a blank line's worth between paragraphs
        width="100%",
    )


def _rows(items: list[PhotoStack | Note]) -> list[list[PhotoStack | Note]]:
    """Group the gallery into rows of one stack plus the note beside it.

    A note listed right after a stack sits to its right; a note listed right
    before a stack sits to its left. Anything unpaired gets a row of its own.
    """
    rows: list[list[PhotoStack | Note]] = []
    row: list[PhotoStack | Note] = []
    for item in items:
        has_stack = any(isinstance(i, PhotoStack) for i in row)
        has_note = any(isinstance(i, Note) for i in row)
        full = (has_stack and has_note) or (has_stack and isinstance(item, PhotoStack)) or (
            has_note and isinstance(item, Note)
        )
        if full:
            rows.append(row)
            row = []
        row.append(item)
    if row:
        rows.append(row)
    return rows


def _row(items: list[PhotoStack | Note]) -> rx.Component:
    return rx.flex(
        *[photo_stack(i) if isinstance(i, PhotoStack) else note_block(i) for i in items],
        flex_direction=["column", "column", "row"],  # side by side once there's room
        justify="center",
        align="center",  # the note sits vertically centered on its stack
        gap="clamp(48px, 12%, 140px)",  # generous gaps keep it sparse
        width="100%",
    )


def _gallery() -> rx.Component:
    return rx.vstack(
        *[_row(r) for r in _rows(GALLERY)],
        spacing="0",
        gap="56px",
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
