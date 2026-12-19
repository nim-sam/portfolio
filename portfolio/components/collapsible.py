"""A header that expands/collapses its content on click."""

import reflex as rx

from portfolio.styles import colors, motion


class CollapsibleState(rx.State):
    """Tracks which collapsibles are open, keyed by their unique id."""

    open_ids: set[str] = set()

    def toggle_item(self, id: str):
        if id in self.open_ids:
            self.open_ids.remove(id)
        else:
            self.open_ids.add(id)


def _transition(*properties: str) -> str:
    return ", ".join(
        f"{prop} {motion.EXPAND_DURATION} {motion.EASE_IN_OUT}" for prop in properties
    )


def _chevron(is_open) -> rx.Component:
    return rx.icon(
        "chevron-down",
        flex_shrink="0",
        scale="70%",
        opacity="50%",
        transform=rx.cond(is_open, "rotate(180deg)", "rotate(0deg)"),
        transition=_transition("transform"),
    )


def _expander(content: rx.Component, is_open) -> rx.Component:
    """Animates to the content's real height (grid rows 0fr <-> 1fr).

    Unlike a max-height transition, this takes the same time and follows the
    same curve in both directions, and it never clips tall content.
    """
    return rx.box(
        rx.box(
            rx.box(content, padding="1em"),
            overflow="hidden",
            min_height="0",  # lets the grid row shrink to 0
        ),
        display="grid",
        grid_template_rows=rx.cond(is_open, "1fr", "0fr"),
        opacity=rx.cond(is_open, "1", "0"),
        transition=_transition("grid-template-rows", "opacity"),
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
        _expander(content, is_open),
        width="100%",
        border_color=colors.BORDER,
        border_radius="8px",
        spacing="0",
    )
