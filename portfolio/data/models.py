"""Plain data shapes for the site's content, decoupled from any UI code."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Link:
    label: str
    href: str
    external: bool = True


@dataclass(frozen=True)
class NavItem:
    label: str
    anchor: str  # section id, without the leading "#"

    @property
    def href(self) -> str:
        return f"#{self.anchor}"


@dataclass(frozen=True)
class Education:
    image: str
    program: str
    school: str
    date: str
    gpa: str | None = None


@dataclass(frozen=True)
class Job:
    image: str | None  # logo path; None shows a placeholder icon
    title: str
    company: str
    date: str
    summary: str = ""  # one-liner under the title
    compact: bool = False  # True: one plain line (title, company, dates), no summary


VIDEO_EXTENSIONS = (".mp4", ".webm", ".mov")


@dataclass(frozen=True)
class Media:
    """One image, GIF or video shown in a project's carousel."""

    src: str
    alt: str = ""
    aspect: str | None = None  # "width/height", reserves space before it loads
    poster: str | None = None  # still frame shown before a video plays

    @property
    def is_video(self) -> bool:
        return self.src.lower().endswith(VIDEO_EXTENSIONS)


@dataclass(frozen=True)
class Project:
    id: str
    name: str
    skills: list[str]
    description: str
    url: str | None  # repo / demo link; None renders the title without a link
    media: list[Media] = field(default_factory=list)  # empty: card doesn't expand


@dataclass(frozen=True)
class Photo:
    src: str
    alt: str = ""
    vertical: bool = False  # portrait prints are 3:4, landscape prints 4:3
    # Which part stays visible when cropped to that shape (CSS object-position).
    focus: str = "center"


@dataclass(frozen=True)
class PhotoStack:
    """A small deck of prints in the About gallery; clicking cycles the top one."""

    photos: list[Photo]
    caption: str = ""
    size: str = "md"  # "sm" | "md" | "lg"
    nudge: str = "0px"  # vertical offset on wide screens, for an uneven hang
