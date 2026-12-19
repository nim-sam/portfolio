"""Featured projects, rendered in the order listed."""

from portfolio.data.models import Project

PROJECTS = [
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
    Project(
        id="proj1",
        name="GitPort",
        skills=["Go", "SSH", "Charmbracelet"],
        description="CLI for self-hosting LAN-accessible Git repositories on your local machine.",
        url="https://github.com/nim-sam/gitport",
        points=[
            "Self-hosts any local Git repository by cloning it into a managed bare repository and exposing it over SSH on a user-defined port.",
            "Implements server-level and repository-level access control, supporting admin roles and granular read/write permissions.",
            "Provides an SSH-accessible TUI for live server monitoring, including commit history, diffs, permission changes, and log inspection.",
        ],
    ),
]
