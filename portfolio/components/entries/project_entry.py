import reflex as rx

from portfolio.components.badges import featured_badge, skill_badge
from portfolio.components.carousel import media_carousel
from portfolio.components.collapsible import collapsible, transition
from portfolio.components.entries.parts import entry_description, entry_title
from portfolio.components.panel import entry_card
from portfolio.data.models import Media, Project
from portfolio.styles import colors, fonts


def _title_link(project: Project) -> rx.Component:
    if project.url is None:
        return entry_title(project.name)
    return rx.link(
        rx.hstack(
            entry_title(project.name, color="inherit"),
            rx.icon("link", stroke_width=2, size=13),
            align="center",
        ),
        href=project.url,
        underline="none",
        is_external=True,
        color=colors.TEXT_STRONG,
    )


def _media_summary(media: list[Media]) -> str:
    """e.g. "1 video · 2 images"."""
    videos = sum(m.is_video for m in media)
    images = len(media) - videos
    parts = [f"{videos} video{'s' if videos > 1 else ''}"] if videos else []
    if images:
        parts.append(f"{images} image{'s' if images > 1 else ''}")
    return " · ".join(parts)


def _media_hint(project: Project, is_open) -> rx.Component:
    """Quiet line saying what expands; brightens on card hover."""
    return rx.hstack(
        rx.icon(
            "chevron-right",
            size=14,
            transform=rx.cond(is_open, "rotate(90deg)", "rotate(0deg)"),
            transition=transition("transform"),
        ),
        rx.text(
            rx.cond(is_open, "Hide media", _media_summary(project.media)),
            size="1",
            font_family=fonts.DISPLAY,
        ),
        class_name="media-hint",
        spacing="1",
        align="center",
        color=colors.TEXT_SUBTLE,
        transition="color 0.15s",
    )


def _header(project: Project, is_open=None) -> rx.Component:
    return rx.vstack(
        rx.flex(
            rx.flex(
                _title_link(project),
                featured_badge() if project.featured else rx.fragment(),
                gap="12px",
                align="center",
            ),
            rx.flex(
                *[skill_badge(skill) for skill in project.skills],
                gap="8px",
                flex_wrap="wrap",
                justify="end",
            ),
            gap="8px",
            justify="between",
            width="100%",
        ),
        entry_description(project.description),
        _media_hint(project, is_open) if is_open is not None else rx.fragment(),
        width="100%",
    )


def _featured_props(project: Project) -> dict:
    """Featured cards get a lighter border and sparkles glinting on it."""
    if not project.featured:
        return {}
    return {
        "border_color": colors.BORDER_FEATURED,
        "position": "relative",  # sparkles are placed on the border
        "custom_attrs": {"data-sparkle": ""},
    }


def project_entry(project: Project) -> rx.Component:
    """Card that expands into a media carousel; static when there's no media."""
    featured = _featured_props(project)
    if not project.media:
        return entry_card(_header(project), **featured)
    hover_border = colors.BORDER_FEATURED_HOVER if project.featured else colors.BORDER_STRONG
    return entry_card(
        collapsible(
            lambda is_open: _header(project, is_open),
            media_carousel(project.media, project.id),
            project.id,
            padding="16px 0 0",  # flush with the header's left and right edges
            show_chevron=False,
        ),
        # Expandable cards respond to hover: stronger border, brighter hint.
        _hover={"border_color": hover_border, "& .media-hint": {"color": colors.TEXT}},
        transition="border-color 0.15s",
        **featured,
    )
