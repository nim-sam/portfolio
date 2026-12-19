import reflex as rx

from portfolio.components.bullet_list import bullet_list
from portfolio.components.collapsible import collapsible
from portfolio.components.images import thumbnail
from portfolio.data.models import Job
from portfolio.styles import colors, fonts


def _header(job: Job) -> rx.Component:
    return rx.hstack(
        thumbnail(job.image, wrapped=True),
        rx.vstack(
            rx.flex(
                rx.heading(job.title, size="3", font_family=fonts.DISPLAY),
                rx.text("@ " + job.company, size="1", font_style="Italic"),
                direction="row",
                width="100%",
                flex_wrap="wrap",
                gap="8px",
            ),
            rx.flex(
                rx.text(job.date, size="1", flex_shrink="1", color=colors.TEXT_MUTED),
                direction="row",
                width="100%",
                justify="between",
            ),
            width="100%",
            gap="6px",
        ),
        width="100%",
    )


def job_entry(job: Job) -> rx.Component:
    return collapsible(_header(job), rx.hstack(bullet_list(job.points)), job.id)
