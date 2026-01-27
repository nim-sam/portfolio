"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx
from reflex.components.el import title
from reflex.style import set_color_mode

from portfolio.elements.button_link import buttonlink
from portfolio.elements.collapsible import collapsible
from portfolio.elements.footer import footer
from portfolio.elements.navbar import navbar
from portfolio.elements.palette import palette
from rxconfig import config


class State(rx.State):
    """The app state."""


def ProjectEntry(name, skills, description, points, url, id: str):
    skillset = skills.split(",")

    header = rx.vstack(
        rx.flex(
            rx.flex(
                rx.link(
                    rx.hstack(
                        rx.heading(name, size="4", font_family="DM mono"),
                        rx.icon("link", stroke_width=2, size=13),
                        align="center",
                    ),
                    href=url,
                    underline="none",
                    diection="column",
                    is_external=True,
                    color="white",
                ),
                gap="16px",
            ),
            rx.flex(
                *[
                    rx.badge(
                        rx.text(
                            skill,
                            weight="regular",
                            color_scheme="gray",
                            size="1",
                        ),
                        radius="full",
                    )
                    for skill in skillset
                ],
                gap="8px",
                flex_wrap="wrap",
                justify="end",
            ),
            gap="8px",
            justify="between",
            width="100%",
        ),
        rx.text(description, font_size="13px", width="100%", weight="light"),
        width="100%",
    )

    content = (
        rx.list.unordered(
            *[
                rx.list.item(
                    r,
                    weight="light",
                    margin_bottom="16px",
                    font_size="13px",
                    color="#b0b0b0",
                )
                for r in points
            ]
        ),
    )
    return rx.box(
        collapsible(header, content, id),
        border_width="1px",
        padding="16px",
        border_color=palette.BD,
        bg="#191919",
        width="100%",
    )


def ProfessionalEntry(image, job_title, company, date, points, id: str):
    header = rx.hstack(
        rx.box(
            rx.image(
                src=image,
                border_radius="8px",
                height="100%",
                width="100%",
                object_fit="cover",
            ),
            height="50px",
            width="50px",
            flex_shrink="0",
        ),
        rx.vstack(
            rx.flex(
                # Title
                rx.heading(
                    job_title,
                    size="3",
                    font_family="DM mono",
                ),
                # Company
                rx.text(
                    "@ " + company,
                    size="1",
                    font_style="Italic",
                    # color="#707070"
                ),
                direction="row",
                width="100%",
                flex_wrap="wrap",
                gap="8px",
            ),
            rx.flex(
                # Date
                rx.text(date, size="1", flex_shrink="1", color="#b0b0b0"),
                direction="row",
                width="100%",
                justify="between",
            ),
            width="100%",
            gap="6px",
        ),
        width="100%",
    )

    content = (
        rx.hstack(
            rx.list.unordered(
                *[
                    rx.list.item(
                        r,
                        weight="light",
                        margin_bottom="16px",
                        font_size="13px",
                        color="#b0b0b0",
                    )
                    for r in points
                ]
            ),
        ),
    )

    return collapsible(header, content, id)


def EducationEntry(image, program, school, date, points, id: str):
    header = rx.flex(
        rx.image(
            src=image,
            border_radius="8px",
            height="50px",
            width="50px",
            object_fit="cover",
        ),
        rx.vstack(
            rx.flex(
                # Title
                rx.heading(school, size="3", font_family="DM mono"),
                # Date
                rx.text(
                    "| " + date,
                    size="1",
                ),
                width="100%",
                flex_wrap="wrap",
                gap="8px",
            ),
            rx.flex(
                # Program
                rx.text(
                    program,
                    size="1",
                    color="#b0b0b0",
                ),
                width="100%",
                justify="between",
            ),
            width="100%",
        ),
        width="100%",
        gap="12px",
    )

    content = rx.hstack(
        rx.list.unordered(
            *[
                rx.list.item(
                    r,
                    weight="light",
                    margin_bottom="16px",
                    font_size="13px",
                    color="#b0b0b0",
                )
                for r in points
            ]
        ),
    )

    return collapsible(header, content, id)


def flex_image(src, **kwargs):
    return rx.card(
        rx.image(
            src=src,
            width="100%",
            object_fit="cover",
            border_radius="6px",
            **kwargs,
        ),
        size="1",
        variant="ghost",
        width="100%",
    )


def page_template(content):
    return rx.box(
        navbar(),
        rx.vstack(
            rx.box(
                height="5em",
            ),
            rx.center(
                rx.flex(
                    content,
                    direction="column",
                    align="center",
                    width="100%",
                ),
                width="100%",
            ),
            rx.vstack(height="10em"),
            rx.center(footer(), width="100%"),
            width="100%",
        ),
        height="100%",
        width="100%",
    )


def hero_section():
    page_content = rx.vstack(
        rx.center(
            rx.vstack(
                rx.hstack(
                    rx.image(
                        src="/logo.png",
                        width="8em",
                        draggable=False,
                        on_context_menu=rx.prevent_default,
                    ),
                    rx.vstack(
                        rx.heading("Nadeem Samaali", size="9", font_family="DM mono"),
                        rx.text(
                            "Software Developper & Builder",
                            color="#808080",
                        ),
                    ),
                    align="end",
                ),
                rx.vstack(),
                rx.vstack(
                    rx.flex(
                        rx.badge(
                            rx.flex(
                                rx.icon("graduation_cap", scale="80%"),
                                rx.text("Computer Engineering @ McGill"),
                                align="center",
                                gap="6px",
                                margin="1",
                            ),
                            radius="full",
                            variant="soft",
                            color_scheme="gray",
                        ),
                        rx.badge(
                            rx.flex(
                                rx.icon("map_pin", scale="80%"),
                                rx.text("Montreal, QC"),
                                align="center",
                                gap="6px",
                                margin="1",
                            ),
                            radius="full",
                            variant="soft",
                            color_scheme="gray",
                        ),
                        gap="8px",
                        flex_wrap="wrap",
                    ),
                    rx.divider(),
                    rx.text(
                        "Deep-level engineering with a builder’s mindset. I specialize in software systems, robotics, and the occasional ambitious experiment. I build to learn, I break to improve, and I build for the hell of it.",
                        # align="center",
                        width="100%",
                        font_size="16px",
                        weight="light",
                        font_family="DM mono",
                        color="#b0b0b0",
                    ),
                    rx.vstack(height="1.5em"),
                    rx.text(
                        " Feel free to connect via ",
                        rx.link(
                            rx.flex(
                                "LinkedIn",
                                rx.icon("arrow_up_right", size=14),
                                display="inline-flex",
                                align="center",
                                gap="1",
                            ),
                            href="https://www.linkedin.com/in/nadeem-samaali/",  # [cite: 2]
                            color="#d0d0d0",
                            underline="always",
                            is_external=True,
                        ),
                        " or check out my work on ",
                        rx.link(
                            rx.flex(
                                "GitHub",
                                rx.icon("arrow_up_right", size=14),
                                display="inline-flex",
                                align="center",
                                gap="1",
                            ),
                            href="https://github.com/nim-sam",  # [cite: 2]
                            color="#d0d0d0",
                            underline="always",
                            is_external=True,
                        ),
                        ". ",
                        "For inquiries, ",
                        rx.link(
                            rx.flex(
                                "email",
                                rx.icon("arrow_up_right", size=14),
                                display="inline-flex",
                                align="center",
                                gap="1",
                            ),
                            href="mailto:nadeem.samaali@mail.mcgill.ca",  # [cite: 2]
                            color="#d0d0d0",
                            underline="always",
                        ),
                        " me.",
                        font_family="DM mono",
                        font_size="14px",
                        direction="column",
                        color="#b0b0b0",
                    ),
                    # max_width="600px",
                    border_width="1px",
                    border_color=palette.BD,
                    padding="40px",
                    bg="#191919",
                ),
                rx.vstack(height="1em"),
                rx.vstack(height="1em"),
                rx.vstack(
                    rx.icon("chevrons_down", justify="start"),
                    width="100%",
                    align="center",
                ),
                width="100%",
            ),
            height="90vh",
            width="100%",
            # border_width="1px"
        ),
        width="100%",
        # border_width="1px",
    )

    return page_content


def home_section():
    page_content = rx.center(
        ## OPENING SCREEN
        rx.vstack(
            rx.flex(
                rx.vstack(
                    rx.markdown(
                        """
                        **Hi! I'm Nadeem.**
                        """,
                        font_family="DM mono",
                    ),
                    rx.markdown(
                        """
                        A 20-year-old Computer Engineering student at McGill with a strong interest in systems programming, automation,
                        and software development. More than any specific domain, what drives me is a desire to understand how systems
                        actually work, and how to make them simpler, more reliable, and easier to use.
                        """,
                        font_size="14px",
                        # width="50%",
                        weight="light",
                        color="#d0d0d0",
                    ),  ## PARAGRAPH 1
                    rx.markdown(
                        """
                        **This mindset shapes how I approach problem solving.**
                        """,
                        font_family="DM mono",
                    ),
                    rx.markdown(
                        """
                        Using the popular language or framework doesn't always translate to solving a problem at hand. My design approach
                        often involves learning unconventional, often gnarly, tools to build and deploy software to better meet stakeholder needs.
                        """,
                        font_size="14px",
                        color="#d0d0d0",
                        # width="50%"
                    ),
                    rx.markdown(
                        """
                        Whether it means learning a new language that transpiles to memory-safe C, or developping full-stack web apps using
                        pure python, my curiosity for new technologies is fueled by one question,
                        """,
                        font_size="14px",
                        color="#d0d0d0",
                        # width="50%",
                        weight="light",
                    ),
                    rx.markdown(
                        """
                        **What is the path of least resistence?**
                        """,
                        # width="50%",
                        align="center",
                        font_family="DM mono",
                        # color="#b0b0b0"
                    ),
                    rx.markdown(
                        """
                        i.e. choosing designs that reduce friction for users, developers, and the system itself, even if they’re unconventional.
                        """,
                        # width="50%",
                        weight="light",
                        color="#d0d0d0",
                        font_size="14px",
                    ),
                    # width=["100%", "100%", "50%"],
                    border_width="1px",
                    border_color=palette.BD,
                    border_radius="2px",
                    bg="#191919",
                    padding="40px",
                ),
                # direction=["column", "column", "row"],
                # gap="4px",
                justify="between",
                flex_wrap="wrap",
                width="100%",
            ),
            width="100%",
        ),
        width="100%",
    )

    return page_content


def about_section():
    page_content = rx.center(
        rx.vstack(
            rx.flex(
                rx.vstack(
                    rx.heading("ACADEMIC", size="2"),
                    width=["100%", "100%", "15%"],
                    flex_grow="1",
                ),
                rx.vstack(
                    EducationEntry(
                        "/mcgill_logo.jpeg",
                        "Bachelor of Engineering (BEng.) in Computer Engineering",
                        "McGill University",
                        "2024 - 2028 (Expected)",
                        [
                            "Relevant Courses : Data Structures & Algorithms, Softwares and Systems (Bash, Linux, C), Computer Organization (CPU anatomy, Memory Hierarchy)"
                        ],
                        "educ1",
                    ),
                    flex_grow="1",
                    width=["100%", "100%", "75%"],
                    min_width="350px",
                ),
                flex_wrap="wrap",
                column_gap="60px",
                row_gap="10px",
                width="100%",
                justify="between",
            ),
            rx.vstack(height="1.5em"),
            rx.flex(
                rx.vstack(
                    rx.heading("PROFESSIONAL", size="2"),
                    width=["100%", "100%", "15%"],
                    flex_grow="1",
                ),
                rx.vstack(
                    ProfessionalEntry(
                        "/matrox_logo.jpg",
                        "Applications Engineering Intern",
                        "Matrox Video Inc.",
                        "May 2025 - Aug. 2025",
                        [
                            "Designed and deployed a C#/.NET automation tool to parse and analyze product diagnostic logs from REST APIs, streamlining troubleshooting workflows for technical support engineers.",
                            "Engineered two production-ready Lua applications for touch-panel integration; both were selected for the official customer SDK, improving deployment and client usability.",
                            "Analyzed RTP/RTSP network traffic with Wireshark to debug customer reported issues for various product lines, resolving 10+ high-priority software tickets",
                        ],
                        "prof1",
                    ),
                    ProfessionalEntry(
                        "/csm_logo.png",
                        "Scientific Educator",
                        "Centre des sciences de Montréal",
                        "Jun. 2024 - Aug. 2024",
                        [
                            "Guided and assisted visitors through exhibitions and activities, answering questions, providing accurate information, and ensuring a welcoming and supportive experience.",
                            "Facilitated hands-on activities and workshops for diverse audiences, including individuals, families, and school groups, by supporting tinkering projects and leading interactive science demonstrations.",
                            "Prepared and delivered educational content by setting up experiments and demonstrations that made scientific concepts engaging and accessible to all audiences.",
                        ],
                        "prof2",
                    ),
                    ProfessionalEntry(
                        "/atwater_logo.jpg",
                        "Digital Literacy Facilitator",
                        "Atwater Library and Computer Center",
                        "Oct. 2022 - Jun. 2023",
                        [
                            "Led digital literacy workshops tailored to diverse groups, from beginners to advanced users, covering topics such as basic computer skills, online safety and productivity skills.",
                            "Maintained instructional materials, including guides and handouts to support ongoing learning.",
                            "Facilitated access to online educational resources, empowering participants with skills to enhance their personal and professional growth.",
                        ],
                        "prof3",
                    ),
                    flex_grow="1",
                    width=["100%", "100%", "75%"],
                    min_width="350px",
                    spacing="5",
                ),
                width="100%",
                column_gap="60px",
                row_gap="10px",
                flex_wrap="wrap",
                justify="between",
            ),
            margin_top="1em",
            width="100%",
        )
    )

    return page_content


def project_section() -> rx.Component:
    page_content = rx.vstack(
        ProjectEntry(
            "AutoLeet",
            "V,GraphQL,Low-Level HTTP requests",
            "CLI for retrieving and pushing accepted LeetCode submissions to GitHub in an organized portfolio.",
            [
                "Authenticates against LeetCode using session cookies to programmatically fetch accepted submissions without browser automation.",
                "Retrieves submission metadata and source code via LeetCode’s internal APIs and organizes solutions by problem ID and title.",
                "Pushes synchronized submissions to a user-defined GitHub repository using a Personal Access Token, enabling automated portfolio versioning.",
            ],
            "https://github.com/nim-sam/auto-leet",
            "proj2",
        ),
        ProjectEntry(
            "DeadLocked",
            "Python,Textual,Google GenAI",
            "Chaotic, AI-powered, text-based adventure game inspired by Dungeons & Dragons.",
            [
                "AI-driven narrative engine that generates story progression dynamically from user input using Google Gemini.",
                "Turn-based decision system where actions are resolved using character attributes (STR, DEX, INT, CHA) combined with randomized card modifiers.",
                "Deterministic game loop coordinating AI responses, stat mutation, and UI refresh without blocking the terminal.",
            ],
            "https://github.com/nim-sam/deadlocked",
            "proj3",
        ),
        ProjectEntry(
            "GitPort",
            "Go, SSH, Charmbracelet",
            "CLI for self-hosting LAN-accessible Git repositories on your local machine.",
            [
                "Self-hosts any local Git repository by cloning it into a managed bare repository and exposing it over SSH on a user-defined port.",
                "Implements server-level and repository-level access control, supporting admin roles and granular read/write permissions.",
                "Provides an SSH-accessible TUI for live server monitoring, including commit history, diffs, permission changes, and log inspection.",
            ],
            "https://github.com/nim-sam/gitport",
            "proj1",
        ),
        # spacing="6",
        width="100%",
    )

    return page_content


def section_heading(title, id):
    return rx.box(
        rx.heading(
            title,
            color="#707070",
            weight="bold",
            size="3",
            id=id,
            scroll_margin_top="6em",
            margin_top="2em",
            font_family="DM mono",
        ),
        rx.divider(),
        width="100%",
    )


def full_page():
    concat = rx.vstack(
        hero_section(),
        section_heading("ABOUT", "about"),
        home_section(),
        section_heading("EXPERIENCE", "experience"),
        about_section(),
        section_heading("PROJECTS", "projects"),
        project_section(),
        width=["80%", "80%", "60%"],
    )

    return page_template(concat)


app = rx.App(
    stylesheets=[
        "styles.css",
        "https://fonts.googleapis.com/css2?family=DM+Mono:ital,wght@0,300;0,400;0,500;1,300;1,400;1,500&family=JetBrains+Mono:ital,wght@0,100..800;1,100..800&family=Victor+Mono:ital,wght@0,100..700;1,100..700&display=swap",
        "https://fonts.googleapis.com/css2?family=JetBrains+Mono:ital,wght@0,100;0,200;0,300;0,400;0,500;0,600;0,700;1,100;1,200;1,300;1,400;1,500;1,600;1,700&display=swap",
    ],
    style={
        "font_family": "JetBrains Mono",
        "font_size": "16px",
        "bg": palette.BG,
    },
    theme=rx.theme(
        appearance="dark",
        accent_color="gray",
        panel_background="translucent",
    ),
)

app.add_page(full_page(), route="/", title="Nadeem Samaali")
