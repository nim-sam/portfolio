"""Fixed top navigation bar with desktop and mobile variants."""

import reflex as rx

from portfolio.components.images import protected_image
from portfolio.components.links import nav_link, resume_nav_link
from portfolio.data import profile
from portfolio.data.navigation import NAV_ITEMS, RESUME_FILE, RESUME_LABEL
from portfolio.styles import colors, fonts
from portfolio.utils.assets import ASSETS_DIR
from portfolio.utils.scroll import scroll_to, scroll_to_top

# Checked at compile time, so the button never links to a missing file.
HAS_RESUME = (ASSETS_DIR / RESUME_FILE).is_file()
RESUME_URL = f"/{RESUME_FILE}"


def _home_link(*children) -> rx.Component:
    return rx.link(
        rx.hstack(*children, align_items="center"),
        href="/",
        underline="none",
        color=colors.TEXT_STRONG,
        on_click=[rx.prevent_default, scroll_to_top()],
    )


def _desktop() -> rx.Component:
    return rx.hstack(
        _home_link(
            rx.heading(profile.NAME, size="3", weight="bold", font_family=fonts.DISPLAY),
            rx.heading(f"/ {profile.HANDLE}", size="2", weight="light"),
        ),
        rx.hstack(
            *[nav_link(item) for item in NAV_ITEMS],
            resume_nav_link(RESUME_LABEL, RESUME_URL) if HAS_RESUME else rx.fragment(),
            justify="end",
            spacing="5",
        ),
        justify="between",
        align_items="center",
    )


def _mobile() -> rx.Component:
    return rx.hstack(
        _home_link(
            protected_image(profile.LOGO, width="2.50em", height="auto", border_radius="25%"),
            rx.heading(profile.NAME, size="5", weight="bold"),
            rx.heading(f"/ {profile.HANDLE}", size="3", weight="light"),
        ),
        rx.menu.root(
            rx.menu.trigger(rx.icon("menu", size=30)),
            rx.menu.content(
                *[
                    rx.menu.item(item.label, on_select=scroll_to(item.anchor))
                    for item in NAV_ITEMS
                ],
                *(
                    [rx.menu.item(RESUME_LABEL, on_select=rx.redirect(RESUME_URL, is_external=True))]
                    if HAS_RESUME
                    else []
                ),
            ),
            justify="end",
        ),
        justify="between",
        align_items="center",
    )


def navbar() -> rx.Component:
    return rx.box(
        rx.desktop_only(_desktop()),
        rx.mobile_and_tablet(_mobile()),
        bg=colors.BG_TRANSLUCENT,
        border_bottom_width="1px",
        border_bottom_color=colors.BORDER_SUBTLE,
        padding="1em",
        position="fixed",
        z_index="5",
        width="100%",
        backdrop_filter="blur(3px)",
    )
