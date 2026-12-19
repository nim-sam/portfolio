"""The About section: a short intro, then a sparse gallery of photo stacks
and notes, hung left to right (wrapping onto new rows) in this order.

Each stack shows every photo in its folder under assets/gallery/ (portrait
photos become 3:4 prints, the rest 4:3). A captions.txt in the folder sets
each photo's description and the order, first one on top. Each note sits
vertically centered beside the stack next to it.
"""

from portfolio.data.models import Note, PhotoStack

INTRO = "Write a short intro about yourself here."

GALLERY = [
    PhotoStack(folder="gallery/me-highlights", caption="me highlights", size="lg"),
    Note("A first note about yourself goes here."),
    Note("A second note, placed beside the other stack."),
    PhotoStack(folder="gallery/shots-i-took", caption="shots i took", size="lg"),
]
