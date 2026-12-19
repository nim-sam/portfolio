"""A deck of layered prints that can be shuffled and opened in a lightbox.

The rendered markup already shows the deck at rest. assets/js/photo_stack.js
takes over on load: it animates the shuffling and runs the lightbox (blurred
backdrop, prints that tilt under the cursor) entirely in the browser.
"""

import reflex as rx

from portfolio.data.models import Photo, PhotoStack
from portfolio.styles import colors, fonts

SCRIPT = rx.script(src="/js/photo_stack.js")

STACK_WIDTHS = {"sm": "200px", "md": "260px", "lg": "300px"}
OFFSET_PX = 7  # keep in sync with OFFSET in photo_stack.js
VISIBLE = 3
# Small, varied tilts so a stack looks hand-placed rather than aligned.
TILTS = [-2.5, 3, -4, 1.5, -1, 3.5]

PHOTO_RADIUS = "8px"
CAPTION_HEIGHT = 32  # px, the row under each stack
# How far a full stack extends below its top print (back prints + caption);
# notes are lifted by this so they center on the top print.
BELOW_TOP_PRINT = (VISIBLE - 1) * OFFSET_PX + CAPTION_HEIGHT

# Prints are normalized to one shape per orientation.
LANDSCAPE = (4, 3)
PORTRAIT = (3, 4)


def _shape(photo: Photo) -> tuple[int, int]:
    return PORTRAIT if photo.vertical else LANDSCAPE


def _frame(stack: PhotoStack) -> tuple[int, int]:
    """The stack's box: matches its prints, or square when it mixes both."""
    shapes = {_shape(p) for p in stack.photos}
    return shapes.pop() if len(shapes) == 1 else (1, 1)


def _fit(frame: tuple[int, int], shape: tuple[int, int]) -> dict:
    """Size and center a print of ``shape`` inside the stack's ``frame``."""
    f, p = frame[0] / frame[1], shape[0] / shape[1]
    w, h = (100.0, f / p * 100) if p >= f else (p / f * 100, 100.0)
    return {
        "width": f"{w:.2f}%",
        "height": f"{h:.2f}%",
        "left": f"{(100 - w) / 2:.2f}%",
        "top": f"{(100 - h) / 2:.2f}%",
    }


def _card(stack: PhotoStack, i: int, photo: Photo) -> rx.Component:
    tilt = TILTS[i % len(TILTS)]
    return rx.box(
        rx.image(
            src=photo.src,
            alt=photo.alt,
            width="100%",
            height="100%",
            object_fit="cover",
            object_position=photo.focus,
            draggable=False,
            display="block",
        ),
        custom_attrs={"data-card": "", "data-rot": str(tilt), **({"data-top": ""} if i == 0 else {})},
        position="absolute",
        **_fit(_frame(stack), _shape(photo)),
        border_radius=PHOTO_RADIUS,
        overflow="hidden",  # clips the photo to the rounded corners
        box_shadow="0 10px 24px rgba(0, 0, 0, 0.45)",
        # Resting state matches the script's first layout, so nothing jumps.
        z_index=str(len(stack.photos) - i),
        opacity="1" if i < VISIBLE else "0",
        transform=f"translate({i * OFFSET_PX}px, {i * OFFSET_PX}px) rotate({tilt}deg)",
        transition="transform 0.32s cubic-bezier(0.65, 0, 0.35, 1), opacity 0.32s, translate 0.2s",
    )


def _next_button(stack: PhotoStack) -> rx.Component:
    """Counter that doubles as the shuffle control: sends the top print back."""
    return rx.el.button(
        rx.text(f"1/{len(stack.photos)}", custom_attrs={"data-stack-count": ""}, size="1"),
        rx.icon("chevron-right", size=12),
        custom_attrs={"data-stack-next": ""},
        type="button",
        aria_label=f"{stack.caption or 'Photos'}: next photo",
        display="flex",
        align_items="center",
        gap="2px",
        padding="2px 2px 2px 6px",
        margin_right="-2px",
        border_radius="4px",
        font_family=fonts.DISPLAY,
        color=colors.TEXT_DIM,
        cursor="pointer",
        _hover={"color": colors.TEXT_STRONG, "bg": colors.HOVER},
        transition="color 0.15s, background 0.15s",
    )


def photo_stack(stack: PhotoStack) -> rx.Component:
    """Click a print to view it large; the counter button shuffles the deck."""
    depth = (min(len(stack.photos), VISIBLE) - 1) * OFFSET_PX
    return rx.vstack(
        rx.box(
            *[_card(stack, i, p) for i, p in enumerate(stack.photos)],
            custom_attrs={"data-photo-stack": ""},
            role="button",
            tab_index=0,
            aria_label=f"{stack.caption or 'Photos'}: view photo",
            aria_haspopup="dialog",
            cursor="zoom-in",
            # Lift the top print a little on hover to invite a click.
            _hover={"& [data-top]": {"translate": "0 -4px"}},
            _focus_visible={"outline": f"1px solid {colors.BORDER_STRONG}", "outline_offset": "8px"},
            position="relative",
            width="100%",
            aspect_ratio="{}/{}".format(*_frame(stack)),
            margin_right=f"{depth}px",
            margin_bottom=f"{depth}px",
        ),
        rx.hstack(
            rx.text(stack.caption, size="1", font_family=fonts.DISPLAY, color=colors.TEXT_SUBTLE),
            rx.spacer(),
            _next_button(stack) if len(stack.photos) > 1 else rx.fragment(),
            width="100%",
            align="center",
            height=f"{CAPTION_HEIGHT}px",
            padding_top="8px",
        ),
        width=STACK_WIDTHS.get(stack.size, STACK_WIDTHS["md"]),
        max_width="100%",
        spacing="0",
    )
