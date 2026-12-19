import reflex as rx

from portfolio.components.entries.parts import (
    EXPERIENCE_TITLE_SIZE,
    TITLE_NODE_OFFSET,
    entry_date,
    entry_description,
)
from portfolio.components.images import thumbnail
from portfolio.components.timeline import TimelineItem
from portfolio.data.models import Job
from portfolio.styles import colors, fonts

# Company logos next to main roles (image paths stay in the data).
SHOW_LOGOS = False

# Node offsets that put each timeline node level with the entry's title line:
# the logo's center when logos are shown, otherwise the title line.
_FULL_NODE_OFFSET = "25px" if SHOW_LOGOS else TITLE_NODE_OFFSET
_COMPACT_NODE_OFFSET = "10px"  # half a size-2 text line


def job_entry(job: Job) -> rx.Component:
    """Main role: title @ company, dates on the right, one-line summary. Static;
    the full details live in the CV."""
    return rx.hstack(
        thumbnail(job.image) if SHOW_LOGOS else rx.fragment(),
        rx.vstack(
            rx.flex(
                rx.heading(job.title, size=EXPERIENCE_TITLE_SIZE, font_family=fonts.DISPLAY),
                rx.text("@ " + job.company, size="1", font_style="Italic"),
                rx.spacer(),
                entry_date(job.date),
                direction="row",
                align="baseline",
                width="100%",
                flex_wrap="wrap",
                column_gap="8px",
            ),
            entry_description(job.summary) if job.summary else rx.fragment(),
            width="100%",
            gap="6px",
        ),
        width="100%",
    )


def compact_job_row(job: Job) -> rx.Component:
    """Minor role: a single plain line (title, company, dates). No card, no toggle."""
    return rx.flex(
        rx.text(job.title, size="2", font_family=fonts.DISPLAY, color=colors.TEXT),
        rx.text(job.company, size="1", color=colors.TEXT_MUTED),
        rx.spacer(),
        entry_date(job.date),
        align="baseline",
        column_gap="8px",
        flex_wrap="wrap",
        width="100%",
    )


def job_timeline_item(job: Job, gap_after: str = "0") -> TimelineItem:
    """Pick the right layout for a job and wrap it for the timeline."""
    if job.compact:
        return TimelineItem(
            compact_job_row(job),
            node_offset=_COMPACT_NODE_OFFSET,
            major=False,
            gap_after=gap_after,
        )
    return TimelineItem(
        job_entry(job),
        node_offset=_FULL_NODE_OFFSET,
        gap_after=gap_after,
    )
