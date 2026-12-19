"""Vertical timeline: a line on the left with a node next to each item.

Content-agnostic. Build a list of ``TimelineItem`` and pass it to ``timeline``;
the line automatically runs from the first node to the last.
"""

from dataclasses import dataclass

import reflex as rx

from portfolio.styles import colors

RAIL_WIDTH = "20px"
LINE_WIDTH = "2px"
LINE_COLOR = colors.BORDER
NODE_SIZE = "8px"
MINOR_NODE_SIZE = "6px"


@dataclass(frozen=True)
class TimelineItem:
    content: rx.Component
    # Distance from the top of the item to the node's center; set it so the
    # node lines up with the item's title or logo.
    node_offset: str = "10px"
    major: bool = True  # slightly larger node for highlighted items
    gap_after: str = "16px"  # space before the next item


def _node(item: TimelineItem) -> rx.Component:
    """Small dot in the line's color; major items get a slightly larger one."""
    size = NODE_SIZE if item.major else MINOR_NODE_SIZE
    return rx.box(
        position="absolute",
        top=item.node_offset,
        left="50%",
        transform="translate(-50%, -50%)",
        width=size,
        height=size,
        border_radius="50%",
        bg=LINE_COLOR,
        z_index="1",
    )


def _line(offset: str, first: bool, last: bool) -> rx.Component:
    """Segment of the line inside one item; trimmed to the node on the ends."""
    if first and last:
        return rx.fragment()
    span = {"top": offset, "bottom": "0"} if first else {"top": "0"}
    if last:
        span["height"] = offset
    else:
        span.setdefault("bottom", "0")
    return rx.box(
        position="absolute",
        left="50%",
        transform="translateX(-50%)",
        width=LINE_WIDTH,
        bg=LINE_COLOR,
        **span,
    )


def _row(item: TimelineItem, first: bool, last: bool) -> rx.Component:
    return rx.flex(
        rx.box(
            _line(item.node_offset, first, last),
            _node(item),
            position="relative",
            width=RAIL_WIDTH,
            flex_shrink="0",
        ),
        rx.box(
            item.content,
            flex="1",
            min_width="0",
            padding_bottom="0" if last else item.gap_after,
        ),
        gap="12px",
        width="100%",
        align="stretch",  # rail spans the full item height, so segments connect
    )


def timeline(items: list[TimelineItem]) -> rx.Component:
    return rx.vstack(
        *[_row(item, i == 0, i == len(items) - 1) for i, item in enumerate(items)],
        spacing="0",
        width="100%",
    )
