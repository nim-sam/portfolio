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
    id: str
    image: str
    program: str
    school: str
    date: str
    points: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class Job:
    id: str
    image: str
    title: str
    company: str
    date: str
    points: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class Project:
    id: str
    name: str
    skills: list[str]
    description: str
    url: str
    points: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class AboutBlock:
    text: str
    lead: bool = False  # True renders as an emphasized lead-in line
