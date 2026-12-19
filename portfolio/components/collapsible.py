"""A header that expands/collapses its content on click."""

import reflex as rx

from portfolio.styles import colors


class CollapsibleState(rx.State):
    """Tracks which collapsibles are open, keyed by their unique id."""

    open_ids: set[str] = set()

    def toggle_item(self, id: str):
        if id in self.open_ids:
            self.open_ids.remove(id)
        else:
            self.open_ids.add(id)


def _chevron(is_open) -> rx.Component:
    return rx.icon(
        "chevron-down",
        scale="70%",
        opacity="50%",
        transform=rx.cond(is_open, "rotate(180deg)", "rotate(0deg)"),
        transition="transform 0.2s ease",
    )


def collapsible(header: rx.Component, content: rx.Component, id: str) -> rx.Component:
    """Render ``header`` as a toggle for ``content``. ``id`` must be unique per page."""
    is_open = CollapsibleState.open_ids.contains(id)

    return rx.vstack(
        rx.hstack(
            header,
            rx.spacer(),
            _chevron(is_open),
            on_click=lambda: CollapsibleState.toggle_item(id),
            cursor="pointer",
            width="100%",
        ),
        rx.box(
            rx.box(content, padding="1em"),
            overflow="hidden",
            max_height=rx.cond(is_open, "1000px", "0px"),
            opacity=rx.cond(is_open, "1", "0"),
            transition="max-height 0.5s ease, opacity 0.5s ease",
        ),
        width="100%",
        border_color=colors.BORDER,
        border_radius="8px",
        spacing="0",
    )
