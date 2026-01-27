import reflex as rx

from portfolio.elements.palette import palette


def navbar_link(text: str, url: str) -> rx.Component:
    return rx.link(
        rx.text(text, size="2", weight="light", font_family="DM mono"), href=url
    )


def navbar() -> rx.Component:
    return rx.box(
        rx.desktop_only(
            rx.hstack(
                rx.link(
                    rx.hstack(
                        # rx.image(
                        #    src="/logo.png",
                        #    width="2.50em",
                        #    height="auto",
                        #    border_radius="25%",
                        #    draggable=False,
                        #    on_context_menu=rx.prevent_default,
                        # ),
                        rx.heading(
                            "Nadeem Samaali",
                            size="3",
                            weight="bold",
                            font_family="DM mono",
                        ),
                        rx.heading("/ nim-sam", size="2", weight="light"),
                        align_items="center",
                    ),
                    href="/",
                    underline="none",
                    color="#FEFEFE",
                ),
                rx.hstack(
                    navbar_link("ABOUT", "#about"),
                    navbar_link("EXPERIENCE", "#experience"),
                    navbar_link("PROJECTS", "#projects"),
                    justify="end",
                    spacing="5",
                ),
                justify="between",
                align_items="center",
            ),
        ),
        rx.mobile_and_tablet(
            rx.hstack(
                rx.link(
                    rx.hstack(
                        rx.image(
                            src="/logo.png",
                            width="2.50em",
                            height="auto",
                            border_radius="25%",
                            draggable=False,
                            on_context_menu=rx.prevent_default,
                        ),
                        rx.heading("Nadeem Samaali", size="5", weight="bold"),
                        rx.heading("/ nim-sam", size="3", weight="light"),
                        align_items="center",
                    ),
                    href="/",
                    underline="none",
                    color="#FEFEFE",
                ),
                rx.menu.root(
                    rx.menu.trigger(rx.icon("menu", size=30)),
                    rx.menu.content(
                        rx.menu.item("ABOUT", on_select=rx.redirect("#about")),
                        rx.menu.item(
                            "EXPERIENCE", on_select=rx.redirect("#experience")
                        ),
                        rx.menu.item("PROJECTS", on_select=rx.redirect("#projects")),
                    ),
                    justify="end",
                ),
                justify="between",
                align_items="center",
            ),
        ),
        bg=palette.BG + "CC",
        border_bottom_width="1px",
        border_bottom_color=palette.BD,
        padding="1em",
        position="fixed",
        z_index="5",
        width="100%",
        backdrop_filter="blur(3px)",
    )
