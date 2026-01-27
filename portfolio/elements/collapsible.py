import reflex as rx

from portfolio.elements.palette import palette


class UIState(rx.State):
    # Store the IDs of open collapsibles in a set
    open_ids: set[str] = set()

    def toggle_item(self, id: str):
        if id in self.open_ids:
            self.open_ids.remove(id)
        else:
            self.open_ids.add(id)


def collapsible(header, content, id: str):
    # Check if this specific ID is in the open_ids set
    is_open = UIState.open_ids.contains(id)

    return rx.vstack(
        rx.hstack(
            header,
            rx.spacer(),
            rx.icon(
                "chevron-down",
                scale="70%",
                opacity="50%",
                transform=rx.cond(
                    is_open,
                    "rotate(180deg)",
                    "rotate(0deg)",
                ),
                transition="transform 0.2s ease",
            ),
            # Pass the unique ID to the toggle function
            on_click=lambda: UIState.toggle_item(id),
            cursor="pointer",
            width="100%",
            # padding="0.75em",
        ),
        rx.box(
            rx.box(
                content,
                padding="1em",
            ),
            overflow="hidden",
            max_height=rx.cond(is_open, "1000px", "0px"),
            opacity=rx.cond(is_open, "1", "0"),
            transition="max-height 0.5s ease, opacity 0.5s ease",
        ),
        width="100%",
        # border_width="1px",
        border_color=palette.BD,
        # bg=palette.FG,
        border_radius="8px",
        spacing="0",
    )
