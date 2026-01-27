import reflex as rx

from portfolio.elements.palette import palette


def footer_item(text: str, href: str) -> rx.Component:
    return rx.link(rx.text(text, size="3"), href=href)


def social_link(icon: str, href: str) -> rx.Component:
    return rx.link(rx.icon(icon), href=href)


def socials() -> rx.Component:
    return rx.flex(
        social_link("instagram", "/#"),
        social_link("twitter", "/#"),
        social_link("facebook", "/#"),
        social_link("linkedin", "/#"),
        spacing="3",
        justify="end",
        width="100%",
    )


def footer() -> rx.Component:
    return rx.el.footer(
        # rx.vstack(
        #     rx.flex(
        #         rx.vstack(
        #             rx.hstack(
        #                 rx.image(
        #                     src="/logo.png",
        #                     width="2.25em",
        #                     height="auto",
        #                     border_radius="25%",
        #                 ),
        #                 rx.heading("© 2026 Nadeem Samaali, All rights reserved", size="2", weight="bold"),
        #                 align_items="center",
        #             ),
        #             spacing="4",
        #             align_items=["center", "center", "start"],
        #         ),
        #         justify="between",
        #         spacing="6",
        #         flex_direction=["column", "column", "row"],
        #         width="100%",
        #     ),
        # ),
        rx.container(
            rx.hstack(
                rx.vstack(
                    rx.text(
                        '"Spiteful learning leads to innovation… and occasionally a functioning portfolio." - Unknown',
                        font_size="13px",
                    ),
                    rx.flex(
                        rx.image(
                            src="/logo.png",
                            width="2.25em",
                            height="auto",
                            border_radius="25%",
                            draggable=False,
                            on_context_menu=rx.prevent_default,
                        ),
                        rx.heading(
                            "© 2026 Nadeem Samaali, All rights reserved",
                            size="2",
                            weight="bold",
                        ),
                        align="center",
                        gap="8px",
                        direction="row",
                    ),
                    # border_width="1px",
                    # border_radius="8px",
                    width="50%",
                    height="100%",
                    justify="between",
                ),
                rx.vstack(
                    rx.heading("Let's Connect", size="4"),
                    rx.link(
                        rx.hstack(
                            rx.heading(
                                "LinkedIn",
                                size="3",
                            ),
                            rx.icon("arrow_up_right", stroke_width=2, size=16),
                        ),
                        href="https://www.linkedin.com/in/nadeem-samaali/",
                        underline="none",
                        diection="column",
                        is_external=True,
                    ),
                    rx.link(
                        rx.hstack(
                            rx.heading(
                                "GitHub",
                                size="3",
                            ),
                            rx.icon("arrow_up_right", stroke_width=2, size=16),
                        ),
                        href="https://github.com/nim-sam",
                        underline="none",
                        diection="column",
                        is_external=True,
                    ),
                    rx.link(
                        rx.hstack(
                            rx.heading(
                                "Email",
                                size="3",
                            ),
                            rx.icon("arrow_up_right", stroke_width=2, size=16),
                        ),
                        href="mailto:nadeem.samaali@mail.mcgill.ca",
                        underline="none",
                        diection="column",
                        is_external=True,
                    ),
                    # border_width="1px",
                    # border_radius="8px",
                    width="20%",
                    height="100%",
                ),
                # border_width="1px",
                # border_radius="8px",
                justify="between",
                width="100%",
                height="150px",
            ),
        ),
        border_top_width="1px",
        border_top_color=palette.BD,
        width="100%",
    )
