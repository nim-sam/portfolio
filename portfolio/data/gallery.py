"""The About section: a short intro, then a sparse gallery of photo stacks
and notes, hung left to right (wrapping onto new rows) in this order.

Each stack shows every photo in its folder under assets/gallery/ (portrait
photos become 3:4 prints, the rest 4:3). A captions.txt in the folder sets
each photo's description and the order, first one on top. Each note sits
vertically centered beside the stack next to it.
"""

from portfolio.data.models import Note, PhotoStack

# One string per paragraph, shown in this order.
INTRO = [
    "Hi! I am Nadeem. I am a third-year undergraduate student in computer engineering at McGill University.",
    "For the longest time, I believed I needed to be good at something in order to get started. "
    "Not out of self-doubt, but because I didn't want to be seen trying. "
    "But how can anyone achieve mastery if not by starting somewhere?",
    "At the beginning of my university career, like most of my peers, I didn't know what I was doing. "
    "I knew I had chosen the right path for me, but in the current climate of uncertainty, it's hard to say "
    "I didn't put my choices into question then and there. It's easy to get entangled in a spiraling descent, "
    "which is why I focused on what mattered to me the most: being creative.",
    "Growing up, that meant sketchbooks full of drawings that I would share with the world on my YouTube channel. "
    "It meant founding my own dance crew with some friends, interpreting routines and performing to live audiences. "
    "It meant joining my first competitive robotics team and fumbling a few competitions. "
    "None of it started good, but all of it started anyway.",
    "I now bring that same mindset to my degree and everything outside of it: I try new things for the sake of "
    "trying, and let the getting good come with time.",
    "Fast-forward to today, I still don't know what I'm doing, but this time with confidence.",
]


GALLERY = [
    PhotoStack(folder="gallery/me-highlights", caption="me highlights", size="lg"),
    Note("Get to know more about what I do and what keeps me going."),
    Note("A collection of sceneries I was able to capture on my nikon coolpix digital camera."),
    PhotoStack(folder="gallery/shots-i-took", caption="shots i took", size="lg"),
]
