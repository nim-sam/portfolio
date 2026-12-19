"""Featured projects, rendered in the order listed."""

from portfolio.data.models import Media, Project

PROJECTS = [
    Project(
        id="morse32",
        name="Morse32",
        skills=["C", "STM32", "Embedded"],
        description="Acoustic Morse code communication between two STM32 boards over ultrasound. Course project for Microprocessors.",
        url="https://github.com/nim-sam/morse32",
        media=[
            Media("/projects/morse32/boards.webp", "The two STM32 nodes side by side, each wired to an HC-SR04 sensor on a breadboard", "16/9"),
            Media("/projects/morse32/receiver-closeup.webp", "Close-up of an HC-SR04 ultrasonic sensor and speaker wired to an STM32 board", "4/3"),
            Media("/projects/morse32/uart-output.webp", "Decoded message \"MORSE CODE\" shown in a Bluetooth UART app", "16/9"),
        ],
    ),
    Project(
        id="tandem",
        name="Tandem",
        skills=["React Native", "Go", "UI/UX"],
        description="Day planner that merges your calendar with Montreal transit schedules. Codejam16 \"Best Agent Solution\" prize winner.",
        url="https://github.com/nim-sam/tandem",
        media=[
            Media("/projects/tandem/demo.mp4", "Screen recording of the Tandem app planning a day", "9/16", poster="/projects/tandem/demo-poster.jpg"),
            Media("/projects/tandem/thumbnail.webp", "Tandem app screens over a Montreal transit map", "16/9"),
            Media("/projects/tandem/banner.webp", "Tandem day planner screens", "1600/650"),
        ],
    ),
    Project(
        id="proj1",
        name="GitPort",
        skills=["Go", "SSH", "Bubble Tea"],
        description="CLI for self-hosting LAN-accessible Git servers on your local machine. Built at McHacks13.",
        url="https://github.com/nim-sam/gitport",
        media=[
            Media("/projects/gitport/init.gif", "Terminal demo of initializing a GitPort server", "11/6"),
            Media("/projects/gitport/start.gif", "Terminal demo of starting a GitPort server", "25/14"),
            Media("/projects/gitport/ssh.gif", "Terminal demo of the SSH monitoring interface", "5/3"),
        ],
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
        media=[
            Media("/projects/deadlocked/main.webp", "DeadLocked game screen in the terminal", "1600/1066"),
            Media("/projects/deadlocked/login.webp", "DeadLocked login screen", "1600/1066"),
        ],
    ),
]
