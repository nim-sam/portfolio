"""Featured projects, rendered in the order listed."""

from portfolio.data.models import Project

PROJECTS = [
    Project(
        id="morse32",
        name="Morse32",
        skills=["C", "STM32", "Embedded"],
        description="Acoustic Morse code communication between two STM32 boards over ultrasound. Course project for Microprocessors.",
        url="https://github.com/nim-sam/morse32",
        points=[
            "Architected the firmware of an STM32-based acoustic Morse code communication system, providing requirements for the encoding, transmission, decoding and display subsystems to a team of 4 members with defined interfaces for parallel work.",
            "Re-engineered HC-SR04 ultrasonic sensors to build dedicated transmitter and receiver nodes, enabling point-to-point acoustic communication between two STM32 boards with a self-calibrating receiver.",
            "Developed the transmission and reception drivers in C, sending Morse symbols (dots, dashes, spaces) as timed ultrasonic pulses and decoding them on the receiving end using hardware timers and interrupts.",
        ],
    ),
    Project(
        id="tandem",
        name="Tandem",
        skills=["React Native", "Go", "UI/UX"],
        description="Day planner that merges your calendar with Montreal transit schedules. Codejam16 \"Best Agent Solution\" prize winner.",
        url="https://github.com/nim-sam/tandem",
        points=[
            "Designed the UI/UX of a React Native day planner that merges a user's calendar with greater Montreal transit schedules, surfacing routes, departure and arrival times between consecutive events.",
            "Developed a Go routing backend covering transit routes of 5 regional public transit authorities, providing users with the shortest transit routes to and from calendar events.",
        ],
    ),
    Project(
        id="proj1",
        name="GitPort",
        skills=["Go", "SSH", "Bubble Tea"],
        description="CLI for self-hosting LAN-accessible Git servers on your local machine. Built at McHacks13.",
        url="https://github.com/nim-sam/gitport",
        points=[
            "Developed a lightweight command line interface (CLI) tool in Go that deploys and serves self-hosted LAN-accessible Git servers, enabling portable and secure collaboration over a local network.",
            "Implemented bare Git repository orchestration and persistent server-side configuration, including SSH-based authentication, role-based access control, and automatic mDNS LAN discovery.",
            "Designed an SSH-accessible terminal user interface (TUI) with the Bubble Tea library for real-time server monitoring, commit history and diff visualization, and permission management.",
        ],
    ),
    Project(
        id="brickpi",
        name="BrickPi Courier Robot",
        skills=["Python", "Raspberry Pi", "Robotics"],
        description="Raspberry Pi courier robot that plans its own route around obstacles. Course project for Design Principles and Methods.",
        url=None,
        points=[
            "Designed a live shortest-path algorithm that allows for a Raspberry Pi-controlled courier robot to establish the itinerary to its next location while taking obstacles into account and keeping track of its current location for calibration.",
            "Implemented an ultrasonic-sensor-based displacement error-correction algorithm in Python to maintain accurate positioning during each linear displacement and reduce navigation drift caused by terrain abnormalities.",
        ],
    ),
    Project(
        id="proj2",
        name="AutoLeet",
        skills=["V", "GraphQL", "Low-Level HTTP requests"],
        description="CLI for retrieving and pushing accepted LeetCode submissions to GitHub in an organized portfolio.",
        url="https://github.com/nim-sam/auto-leet",
        points=[
            "Authenticates against LeetCode using session cookies to programmatically fetch accepted submissions without browser automation.",
            "Retrieves submission metadata and source code via LeetCode’s internal APIs and organizes solutions by problem ID and title.",
            "Pushes synchronized submissions to a user-defined GitHub repository using a Personal Access Token, enabling automated portfolio versioning.",
        ],
    ),
    Project(
        id="proj3",
        name="DeadLocked",
        skills=["Python", "Textual", "Google GenAI"],
        description="Chaotic, AI-powered, text-based adventure game inspired by Dungeons & Dragons.",
        url="https://github.com/nim-sam/deadlocked",
        points=[
            "AI-driven narrative engine that generates story progression dynamically from user input using Google Gemini.",
            "Turn-based decision system where actions are resolved using character attributes (STR, DEX, INT, CHA) combined with randomized card modifiers.",
            "Deterministic game loop coordinating AI responses, stat mutation, and UI refresh without blocking the terminal.",
        ],
    ),
]
