import reflex as rx

from portfolio.components.entries.parts import (
    EXPERIENCE_TITLE_SIZE,
    TITLE_NODE_OFFSET,
    entry_date,
    entry_description,
    entry_meta,
)
from portfolio.components.timeline import TimelineItem
from portfolio.data.models import Education
from portfolio.styles import fonts


def education_entry(edu: Education) -> rx.Component:
    """School on the title line with dates on the right, then program and GPA.
    Laid out like a job entry, so the timeline reads consistently."""
    return rx.vstack(
        rx.flex(
            rx.heading(edu.school, size=EXPERIENCE_TITLE_SIZE, font_family=fonts.DISPLAY),
            rx.spacer(),
            entry_date(edu.date),
            align="baseline",
            width="100%",
            flex_wrap="wrap",
            column_gap="8px",
        ),
        entry_description(edu.program),
        entry_meta(f"CGPA {edu.gpa}") if edu.gpa else rx.fragment(),
        width="100%",
        gap="6px",
    )


def education_timeline_item(edu: Education, gap_after: str = "0") -> TimelineItem:
    # Solid node (no ring): education entries don't expand.
    return TimelineItem(
        education_entry(edu), node_offset=TITLE_NODE_OFFSET, gap_after=gap_after
    )
