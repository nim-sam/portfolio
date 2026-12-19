"""App-wide theme configuration consumed by ``rx.App``."""

import reflex as rx

from portfolio.styles import colors, fonts

STYLESHEETS = ["styles.css", *fonts.STYLESHEETS]

BASE_STYLE = {
    "font_family": fonts.BODY,
    "font_size": "16px",
    "bg": colors.BG,
}

THEME = rx.theme(
    appearance="dark",
    accent_color="gray",
    gray_color=colors.GRAY_SCALE,
    panel_background="translucent",
)

# Shared layout values
CONTENT_WIDTH = ["80%", "80%", "60%"]  # responsive width of the main column
NAVBAR_OFFSET = "6em"  # scroll margin so anchors aren't hidden under the navbar
