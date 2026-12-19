"""Experience section: one timeline of roles and education."""

import reflex as rx

from portfolio.components.entries import experience_timeline_items
from portfolio.components.timeline import timeline
from portfolio.data.experience import TIMELINE


def experience_section() -> rx.Component:
    return timeline(experience_timeline_items(TIMELINE))
