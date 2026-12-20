"""Page sections, shared by the navbar and the section headings."""

from portfolio.data.models import NavItem

ABOUT = NavItem("ABOUT", "about")
EXPERIENCE = NavItem("EXPERIENCE", "experience")
PROJECTS = NavItem("PROJECTS", "projects")

NAV_ITEMS = [ABOUT, EXPERIENCE, PROJECTS]

# Resume button, after the sections: opens the PDF in a new tab, where the
# browser's viewer lets visitors read, print or download it. Drop the file at
# assets/resume.pdf; the button only shows once that file exists.
RESUME_LABEL = "RESUME"
RESUME_FILE = "NadeemSamaali_SWE.pdf"  # under assets/
