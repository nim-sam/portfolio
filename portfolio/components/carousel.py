"""Horizontally scrolling strip of images, GIFs and videos.

Two layouts, picked at runtime by assets/js/carousel.js:
  * scroll: fixed-height slides overflow horizontally; snap scrolling + arrows.
  * fit:    all slides fit, so they grow to fill the width at equal heights.

Image slides open in the shared lightbox when clicked.
"""

import reflex as rx

from portfolio.data.models import Media
from portfolio.styles import colors

SCRIPT = rx.script(src="/js/carousel.js")

SLIDE_HEIGHT = 260  # px, in scroll mode
MAX_FIT_HEIGHT = "480px"  # cap in fit mode (keeps a lone portrait video sane)
SLIDE_GAP = "12px"
DEFAULT_ASPECT = "16/9"


def _ratio(aspect: str) -> float:
    w, h = aspect.split("/")
    return float(w) / float(h)


def _media(item: Media) -> rx.Component:
    common = {"height": "100%", "width": "100%", "object_fit": "contain", "display": "block"}
    if item.is_video:
        return rx.el.video(
            src=item.src,
            poster=item.poster,
            controls=True,
            muted=True,
            plays_inline=True,
            preload="metadata",
            aria_label=item.alt,
            **common,
        )
    return rx.image(src=item.src, alt=item.alt, loading="lazy", draggable=False, **common)


def _slide(item: Media) -> rx.Component:
    aspect = item.aspect or DEFAULT_ASPECT
    # Image slides open in the lightbox (assets/js/lightbox.js); videos don't.
    zoomable = (
        {}
        if item.is_video
        else {
            "role": "button",
            "tab_index": 0,
            "aria_label": f"View {item.alt}" if item.alt else "View image",
            "aria_haspopup": "dialog",
            "cursor": "zoom-in",
            "_focus_visible": {"outline": f"1px solid {colors.BORDER_STRONG}", "outline_offset": "2px"},
        }
    )
    return rx.box(
        _media(item),
        class_name="carousel-slide",
        custom_attrs={"data-aspect": f"{_ratio(aspect):.4f}"},
        style={"--aspect": f"{_ratio(aspect):.4f}"},
        height=f"{SLIDE_HEIGHT}px",
        aspect_ratio=aspect,
        max_width="100%",
        flex="0 0 auto",
        scroll_snap_align="start",
        border_radius="6px",
        border_width="1px",
        border_color=colors.BORDER,
        bg=colors.RAISED,
        overflow="hidden",
        **zoomable,
    )


def _scroll(track_id: str, direction: int):
    return rx.call_script(
        f"(() => {{ const t = document.getElementById('{track_id}');"
        f" t.scrollBy({{ left: {direction} * t.clientWidth * 0.8, behavior: 'smooth' }}); }})()"
    )


def _arrow(icon: str, track_id: str, direction: int, label: str) -> rx.Component:
    return rx.box(
        rx.icon(icon, size=16),
        on_click=_scroll(track_id, direction),
        aria_label=label,
        role="button",
        cursor="pointer",
        color=colors.TEXT_SUBTLE,
        padding="4px",
        border_radius="4px",
        _hover={"color": colors.TEXT_STRONG, "bg": colors.HOVER},
        transition="color 0.15s, background 0.15s",
    )


def media_carousel(items: list[Media], id: str) -> rx.Component:
    """``id`` must be unique per page; it names the scroll track for the arrows."""
    track_id = f"carousel-{id}"
    return rx.vstack(
        rx.flex(
            *[_slide(item) for item in items],
            id=track_id,
            custom_attrs={"data-carousel-track": ""},
            gap=SLIDE_GAP,
            overflow_x="auto",
            scroll_snap_type="x mandatory",
            overscroll_behavior_x="contain",
            padding_bottom="8px",
            width="100%",
            style={
                "scrollbar-width": "thin",
                "scrollbar-color": f"{colors.BORDER} transparent",
            },
        ),
        rx.hstack(
            _arrow("chevron-left", track_id, -1, "Previous"),
            _arrow("chevron-right", track_id, 1, "Next"),
            class_name="carousel-controls",
            spacing="1",
            justify="end",
            width="100%",
        ),
        custom_attrs={"data-carousel": "", "data-slide-height": str(SLIDE_HEIGHT)},
        spacing="1",
        width="100%",
        style={
            # Arrows only in scroll mode (hidden until the script decides).
            "& .carousel-controls": {"display": "none"},
            "&[data-mode='scroll'] .carousel-controls": {"display": "flex"},
            # Fit mode: grow in proportion to aspect ratio -> equal heights, full width.
            "&[data-mode='fit'] .carousel-slide": {
                "height": "auto",
                "flex": "var(--aspect) 1 0",
                "min-width": "0",
                "max-height": MAX_FIT_HEIGHT,
            },
        },
    )
