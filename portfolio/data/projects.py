"""Featured projects, rendered in the order listed.

A project's carousel shows every image/video in its ``media_dir`` (a folder
under assets/); a captions.txt there sets descriptions and order. Set
``featured=True`` to badge a project and list it first.
"""

from portfolio.data.models import Project

PROJECTS = [
    Project(
        id="morse32",
        name="Morse32",
        skills=["C", "STM32", "Embedded"],
        description="Acoustic Morse code communication between two STM32 boards over ultrasound. Course project for Microprocessors.",
        url="https://github.com/nim-sam/morse32",
        media_dir="projects/morse32",
        featured=True,
    ),
    Project(
        id="tandem",
        name="Tandem",
        skills=["React Native", "Go", "UI/UX"],
        description="Day planner that merges your calendar with Montreal transit schedules. Codejam16 \"Best Agent Solution\" prize winner.",
        url="https://github.com/nim-sam/tandem",
        media_dir="projects/tandem",
    ),
    Project(
        id="proj1",
        name="GitPort",
        skills=["Go", "SSH", "Bubble Tea"],
        description="CLI for self-hosting LAN-accessible Git servers on your local machine. Built at McHacks13.",
        url="https://github.com/nim-sam/gitport",
        media_dir="projects/gitport",
        featured=True,
    ),
    Project(
        id="brickpi",
        name="BrickPi Courier Robot",
        skills=["Python", "Raspberry Pi", "Robotics"],
        description="Raspberry Pi courier robot that plans its own route around obstacles. Course project for Design Principles and Methods.",
        url=None,
    ),
    Project(
        id="proj2",
        name="AutoLeet",
        skills=["V", "GraphQL", "Low-Level HTTP requests"],
        description="CLI for retrieving and pushing accepted LeetCode submissions to GitHub in an organized portfolio.",
        url="https://github.com/nim-sam/auto-leet",
    ),
    Project(
        id="proj3",
        name="DeadLocked",
        skills=["Python", "Textual", "Google GenAI"],
        description="Chaotic, AI-powered, text-based adventure game inspired by Dungeons & Dragons.",
        url="https://github.com/nim-sam/deadlocked",
        media_dir="projects/deadlocked",
    ),
]
