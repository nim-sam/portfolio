"""Plain data shapes for the site's content, decoupled from any UI code."""

from dataclasses import dataclass

from portfolio.utils.assets import folder_media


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
    # Folder under assets/ whose images/videos fill the carousel (see
    # utils/assets.py); None: the card doesn't expand.
    media_dir: str | None = None
    featured: bool = False  # shows a "Featured" badge and lists the project first

    @property
    def media(self) -> list[Media]:
        if self.media_dir is None:
            return []
        return [Media(f.url, f.alt, f.aspect, f.poster) for f in folder_media(self.media_dir)]


@dataclass(frozen=True)
class Photo:
    src: str
    alt: str = ""
    vertical: bool = False  # portrait prints are 3:4, landscape prints 4:3
    # Which part stays visible when cropped to that shape (CSS object-position).
    focus: str = "center"


@dataclass(frozen=True)
class PhotoStack:
    """A small deck of prints in the About gallery, filled from a folder."""

    folder: str  # under assets/; every image in it becomes a print (see utils/assets.py)
    caption: str = ""
    size: str = "md"  # "sm" | "md" | "lg"

    @property
    def photos(self) -> list[Photo]:
        """Portrait files become 3:4 prints, the rest 4:3."""
        return [Photo(f.url, f.alt, vertical=f.vertical) for f in folder_media(self.folder)]


@dataclass(frozen=True)
class Note:
    """A short note (a sentence or two), centered beside a photo stack in the About gallery."""

    text: str


@dataclass(frozen=True)
class Charm:
    """A small object lying on the hero "desk". Without ``src`` it's a placeholder."""

    src: str | None = None  # ideally a cutout PNG/WebP with a transparent background
    alt: str = ""
    x: str = "10%"  # center, as a share of the screen width
    y: str = "20%"  # center, as a share of the hero's height
    size: int = 88  # px, the longer side
    rotate: float = 0.0  # degrees
