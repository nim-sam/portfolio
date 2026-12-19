"""A short note with a thin rule beside it, for the About gallery."""

import reflex as rx

from portfolio.components.photo_stack import BELOW_TOP_PRINT
from portfolio.data.models import Note
from portfolio.styles import colors

NOTE_WIDTH = "220px"


def note_block(note: Note) -> rx.Component:
    return rx.text(
        note.text,
        size="2",
        color=colors.TEXT_MUTED,
        line_height="1.6",
        width=NOTE_WIDTH,
        max_width="100%",
        padding_left="14px",
        border_left=f"1px solid {colors.BORDER_STRONG}",
        # Rows are centered; this lifts the note to the middle of the top print
        # rather than of the whole stack (back prints and caption included).
        margin_bottom=f"{BELOW_TOP_PRINT}px",
    )
