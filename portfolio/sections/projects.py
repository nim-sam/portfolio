"""Projects section."""

import reflex as rx

from portfolio.components.entries import project_entry
from portfolio.data.projects import PROJECTS


def projects_section() -> rx.Component:
    return rx.vstack(
        *[project_entry(p) for p in PROJECTS],
        width="100%",
    )
