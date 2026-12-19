import reflex as rx

from portfolio.components.badges import skill_badge
from portfolio.components.bullet_list import bullet_list
from portfolio.components.collapsible import collapsible
from portfolio.data.models import Project
from portfolio.styles import colors, fonts


def _title_link(project: Project) -> rx.Component:
    return rx.link(
        rx.hstack(
            rx.heading(project.name, size="4", font_family=fonts.DISPLAY),
            rx.icon("link", stroke_width=2, size=13),
            align="center",
        ),
        href=project.url,
        underline="none",
        is_external=True,
        color=colors.TEXT_STRONG,
    )


def _header(project: Project) -> rx.Component:
    return rx.vstack(
        rx.flex(
            rx.flex(_title_link(project), gap="16px"),
            rx.flex(
                *[skill_badge(skill) for skill in project.skills],
                gap="8px",
                flex_wrap="wrap",
                justify="end",
            ),
            gap="8px",
            justify="between",
            width="100%",
        ),
        rx.text(project.description, font_size="13px", width="100%", weight="light"),
        width="100%",
    )


def project_entry(project: Project) -> rx.Component:
    return rx.box(
        collapsible(_header(project), bullet_list(project.points), project.id),
        border_width="1px",
        padding="16px",
        border_color=colors.BORDER,
        bg=colors.PANEL,
        width="100%",
    )
