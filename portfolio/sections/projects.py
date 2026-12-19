"""Projects section."""

import reflex as rx

from portfolio.components.entries import project_entry
from portfolio.data.projects import PROJECTS


def projects_section() -> rx.Component:
    # Featured projects first; otherwise the order in data/projects.py (stable sort).
    ordered = sorted(PROJECTS, key=lambda p: not p.featured)
    return rx.vstack(
        *[project_entry(p) for p in ordered],
        width="100%",
    )
