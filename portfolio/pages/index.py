"""The single-page portfolio at ``/``."""

import reflex as rx

from portfolio.components.section_heading import section_heading
from portfolio.data import navigation
from portfolio.layout.page import page_template
from portfolio.sections.about import about_section
from portfolio.sections.experience import experience_section
from portfolio.sections.hero import hero_section
from portfolio.sections.projects import projects_section
from portfolio.styles.theme import CONTENT_WIDTH


def index() -> rx.Component:
    return page_template(
        rx.vstack(
            hero_section(),
            section_heading(navigation.ABOUT),
            about_section(),
            section_heading(navigation.EXPERIENCE),
            rx.vstack(),
            experience_section(),
            section_heading(navigation.PROJECTS),
            projects_section(),
            width=CONTENT_WIDTH,
        )
    )
