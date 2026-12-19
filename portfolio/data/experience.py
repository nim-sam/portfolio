"""Academic and professional history."""

from portfolio.data.models import Education, Job

# Newest first (by start date); each entry becomes one node on the timeline.
# Mix Job and Education freely. A Job with compact=True renders as a single
# plain line (title, company, dates) instead of a full entry with a summary.
TIMELINE = [
    Job(
        image="/abb_logo.png",
        title="Product Management Intern",
        company="ABB Electrification Canada Inc.",
        date="Mar. 2026 - Present",
        summary="Building the product management team's portfolio-tracking tool and analyzing 700+ product lines.",
    ),
    Job(
        image="/matrox_logo.jpg",
        title="Applications Engineering Intern",
        company="Matrox Video Inc.",
        date="May 2025 - Aug. 2025",
        summary="Built internal support tooling in C# and shipped Lua integrations in the customer SDK.",
    ),
    Education(
        image="/mcgill_logo.jpeg",
        program="Bachelor of Engineering (BEng) in Computer Engineering, minor in Software Engineering",
        school="McGill University",
        date="Sep. 2024 - Present",
    ),
    Job(
        image="/csm_logo.png",
        title="Scientific Educator",
        company="Centre des sciences de Montréal",
        date="Jun. 2024 - Aug. 2024",
        compact=True,
    ),
    Job(
        image="/atwater_logo.jpg",
        title="Digital Literacy Facilitator",
        company="Atwater Library and Computer Center",
        date="Oct. 2022 - Jun. 2023",
        compact=True,
    ),
]
