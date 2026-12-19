import reflex as rx

from portfolio.components.badges import skill_badge
from portfolio.components.bullet_list import bullet_list
from portfolio.components.collapsible import collapsible
from portfolio.components.entries.parts import entry_description, entry_title
from portfolio.components.panel import entry_card
from portfolio.data.models import Project
from portfolio.styles import colors


def _title_link(project: Project) -> rx.Component:
    if project.url is None:
        return entry_title(project.name)
    return rx.link(
        rx.hstack(
            entry_title(project.name, color="inherit"),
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
        entry_description(project.description),
        width="100%",
    )


def project_entry(project: Project) -> rx.Component:
    return entry_card(collapsible(_header(project), bullet_list(project.points), project.id))
