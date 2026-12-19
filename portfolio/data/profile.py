"""Personal details and contact links."""

from portfolio.data.models import Link

NAME = "Nadeem Samaali"
HANDLE = "nim-sam"
TAGLINE = "Engineering Student, Hardware & Systems Hobbyist, Dancer"
SUMMARY = "Welcome to my corner of the internet. On here, I share what I'm currently working on, and tiny snippets about myself."

LOGO = "/logo.png"

PROGRAM_BADGE = "Computer Engineering @ McGill"
LOCATION = "Montreal, QC"

LINKEDIN = Link("LinkedIn", "https://www.linkedin.com/in/nadeem-samaali/")
GITHUB = Link("GitHub", "https://github.com/nim-sam")
EMAIL = Link("Email", "mailto:nadeem.samaali@mail.mcgill.ca", external=False)

CONTACT_LINKS = [LINKEDIN, GITHUB, EMAIL]

FOOTER_QUOTE = (
    'P.S. I am NOT a web developer by any means. For this website, I used the \'reflex\' library which allowed me to code front-end pages in pure python.'
)
COPYRIGHT = f"© 2026 {NAME}, All rights reserved"
