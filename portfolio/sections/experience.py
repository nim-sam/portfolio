"""Experience section: academic and professional history."""

import reflex as rx

from portfolio.components.entries import education_entry, job_entry
from portfolio.components.spacing import vspace
from portfolio.data.experience import EDUCATION, JOBS


def _labeled_group(label: str, *entries: rx.Component, **list_props) -> rx.Component:
    """A row with a small label column and a wider column of entries."""
    return rx.flex(
        rx.vstack(
            rx.heading(label, size="2"),
            width=["100%", "100%", "15%"],
            flex_grow="1",
        ),
        rx.vstack(
            *entries,
            flex_grow="1",
            width=["100%", "100%", "75%"],
            min_width="350px",
            **list_props,
        ),
        flex_wrap="wrap",
        column_gap="60px",
        row_gap="10px",
        width="100%",
        justify="between",
    )


def experience_section() -> rx.Component:
    return rx.center(
        rx.vstack(
            _labeled_group("ACADEMIC", *[education_entry(e) for e in EDUCATION]),
            vspace("1.5em"),
            _labeled_group("PROFESSIONAL", *[job_entry(j) for j in JOBS], spacing="5"),
            margin_top="1em",
            width="100%",
        )
    )
