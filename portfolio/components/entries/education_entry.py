import reflex as rx

from portfolio.components.bullet_list import bullet_list
from portfolio.components.collapsible import collapsible
from portfolio.components.images import thumbnail
from portfolio.data.models import Education
from portfolio.styles import colors, fonts


def _header(edu: Education) -> rx.Component:
    return rx.flex(
        thumbnail(edu.image),
        rx.vstack(
            rx.flex(
                rx.heading(edu.school, size="3", font_family=fonts.DISPLAY),
                rx.text("| " + edu.date, size="1"),
                width="100%",
                flex_wrap="wrap",
                gap="8px",
            ),
            rx.flex(
                rx.text(edu.program, size="1", color=colors.TEXT_MUTED),
                width="100%",
                justify="between",
            ),
            width="100%",
        ),
        width="100%",
        gap="12px",
    )


def education_entry(edu: Education) -> rx.Component:
    return collapsible(_header(edu), rx.hstack(bullet_list(edu.points)), edu.id)
