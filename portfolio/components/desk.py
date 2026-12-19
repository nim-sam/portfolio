"""Charms scattered behind the hero like objects lying on a desk.

The layer spans the full screen width over the hero, so charms can sit in the
empty space beside the centered content. It only shows on screens wide enough
to have that space; hovering a charm picks it up a little.
"""

import reflex as rx

from portfolio.data.models import Charm
from portfolio.styles import colors

EASE = "cubic-bezier(0.65, 0, 0.35, 1)"
HOVER_SCALE = 1.14
# The round shadow under each charm: darkens and blurs the sand beneath it.
HALO_SPREAD = "-16%"  # how far the shadow reaches past the charm's box
HALO_BLUR = "6px"
HALO = "radial-gradient(circle, rgba(0, 0, 0, 0.55) 0%, rgba(0, 0, 0, 0.3) 40%, transparent 70%)"
HALO_MASK = "radial-gradient(circle, #000 35%, transparent 70%)"  # blur fades out too


def _halo() -> rx.Component:
    """Soft circular shadow that also blurs whatever is behind it (the sand)."""
    return rx.box(
        class_name="charm-halo",
        position="absolute",
        inset=HALO_SPREAD,
        border_radius="50%",
        background=HALO,
        pointer_events="none",
        style={
            "backdrop-filter": f"blur({HALO_BLUR})",
            "-webkit-backdrop-filter": f"blur({HALO_BLUR})",
            "mask-image": HALO_MASK,
            "-webkit-mask-image": HALO_MASK,
            "opacity": "0.85",
            "transition": f"opacity 0.35s {EASE}",
        },
    )


def _placeholder() -> rx.Component:
    """Dashed tile marking where a charm image will go."""
    return rx.center(
        rx.icon("image-plus", size=18, color=colors.TEXT_DIM),
        width="100%",
        height="100%",
        border=f"1px dashed {colors.BORDER_STRONG}",
        border_radius="14px",
        position="relative",  # above the halo
    )


def _charm(charm: Charm) -> rx.Component:
    content = (
        rx.image(
            src=charm.src,
            alt=charm.alt,
            width="100%",
            height="100%",
            object_fit="contain",
            draggable=False,
            position="relative",  # above the halo
        )
        if charm.src
        else _placeholder()
    )
    return rx.box(
        _halo(),
        content,
        role="img" if charm.src else None,
        aria_label=charm.alt or None,
        aria_hidden=None if charm.src else "true",
        position="absolute",
        left=charm.x,
        top=charm.y,
        # Scales down on narrower screens so charms keep to the side space.
        width=f"min({charm.size}px, 9vw)",
        aspect_ratio="1",
        pointer_events="auto",
        style={
            "translate": "-50% -50%",  # x/y are the charm's center
            "rotate": f"{charm.rotate}deg",
            "scale": "1",
            # No filter/opacity here: either would stop the halo blurring the sand.
            "transition": f"scale 0.35s {EASE}",
        },
        _hover={"scale": str(HOVER_SCALE), "& .charm-halo": {"opacity": "1"}},
    )


def desk(charms: list[Charm]) -> rx.Component:
    return rx.box(
        *[_charm(c) for c in charms],
        position="absolute",
        top="0",
        bottom="0",
        left="50%",
        width="100vw",
        transform="translateX(-50%)",
        pointer_events="none",  # only the charms themselves catch the cursor
        display=["none", "none", "block"],  # needs side space beside the content
        z_index="0",
    )
