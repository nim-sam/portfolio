"""Page sections, shared by the navbar and the section headings."""

from portfolio.data.models import NavItem

ABOUT = NavItem("ABOUT", "about")
EXPERIENCE = NavItem("EXPERIENCE", "experience")
PROJECTS = NavItem("PROJECTS", "projects")

NAV_ITEMS = [ABOUT, EXPERIENCE, PROJECTS]
