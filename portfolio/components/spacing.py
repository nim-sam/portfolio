"""Layout spacers."""

import reflex as rx


def vspace(height: str) -> rx.Component:
    """Fixed-height vertical gap."""
    return rx.vstack(height=height)
