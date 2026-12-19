"""Color tokens used across the site.

Every token points at a step of the Radix Themes gray scale (``--gray-1`` to
``--gray-12``), so custom surfaces share the exact shades the built-in
components (badges, dividers, link hovers, menus) use. Swap the tint for the
whole site by changing ``GRAY_SCALE`` (e.g. "slate", "sand", "mauve").

Radix step roles:
    1-2   app / subtle backgrounds
    3-5   component backgrounds (normal, hover, pressed)
    6-8   borders (subtle, default, strong/hover)
    9-10  solid fills / low-emphasis text
    11-12 text (low contrast, high contrast)
"""

GRAY_SCALE = "gray"


def gray(step: int) -> str:
    return f"var(--gray-{step})"


def mix(a: str, b: str, pct_a: int) -> str:
    """Blend two colors; ``pct_a`` percent of ``a``."""
    return f"color-mix(in srgb, {a} {pct_a}%, {b})"


# Surfaces (darkest → lightest)
BG = gray(1)  # page background
PANEL = gray(2)  # bordered cards and panels
RAISED = gray(3)  # elements sitting on a panel (tiles, buttons)
HOVER = gray(4)  # hover state for raised elements
BG_TRANSLUCENT = mix(BG, "transparent", 80)  # frosted navbar

# Borders
BORDER_SUBTLE = gray(5)  # page-level separators (navbar, footer)
BORDER = gray(6)  # card and badge outlines
BORDER_STRONG = gray(7)  # emphasized / hovered outlines
BORDER_FEATURED = gray(8)  # featured project cards
BORDER_FEATURED_HOVER = gray(9)

# Text (highest → lowest emphasis)
TEXT_STRONG = gray(12)  # names, titles
TEXT = mix(gray(12), gray(11), 50)  # body copy, inline links
TEXT_MUTED = gray(11)  # secondary copy, list items, dates
TEXT_SUBTLE = gray(10)  # taglines
TEXT_DIM = gray(9)  # section labels
