"""Text pieces shared by every entry header, so all entries read the same way."""

import reflex as rx

from portfolio.styles import colors, fonts

EXPERIENCE_TITLE_SIZE = "3"
# Puts a timeline node level with a size-3 title line (half its line height).
TITLE_NODE_OFFSET = "11px"


def entry_title(
    text: str, size: str = "4", color: str = colors.TEXT_STRONG
) -> rx.Component:
    """Projects use size 4, experience uses size 3.

    Pass ``color="inherit"`` inside a link so the link's hover color applies.
    """
    return rx.heading(text, size=size, font_family=fonts.DISPLAY, color=color)


def entry_meta(*parts: str) -> rx.Component:
    """Small muted line, e.g. "Company · Dates". Empty parts are skipped."""
    return rx.text(" · ".join(p for p in parts if p), size="1", color=colors.TEXT_MUTED)


def entry_description(text: str) -> rx.Component:
    """One-line summary visible while the entry is collapsed."""
    return rx.text(text, font_size="13px", width="100%", weight="light")


def entry_date(text: str) -> rx.Component:
    """Right-aligned date used on every experience row so they all line up."""
    return rx.text(text, size="1", color=colors.TEXT_SUBTLE, white_space="nowrap")
