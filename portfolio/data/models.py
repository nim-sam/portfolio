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


@dataclass(frozen=True)
class Project:
    id: str
    name: str
    skills: list[str]
    description: str
    url: str | None  # repo / demo link; None renders the title without a link
    points: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class AboutBlock:
    text: str
    lead: bool = False  # True renders as an emphasized lead-in line
