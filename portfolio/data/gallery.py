"""Photo stacks for the About gallery, hung left to right in this order.

Add photos to assets/gallery/ and list them in a stack; the first one is on
top. Prints are cropped to 4:3, or 3:4 with ``vertical=True``; use ``focus``
to choose which part stays visible.
"""

from portfolio.data.models import Photo, PhotoStack

GALLERY = [
    PhotoStack(
        caption="me highlights",
        size="lg",
        photos=[
            Photo("/gallery/me-2.webp", "Me at Twice's concert in Montreal", vertical=True),
            Photo("/gallery/me-3.webp", "Me working on a coding project on my flight to Morocco", vertical=True),
            Photo("/gallery/pocha-2025.webp", "Group photo of Pocha 2025 performers"),
        ],
    ),
    PhotoStack(
        caption="shots i took",
        size="lg",
        nudge="64px",
        photos=[
            Photo("/gallery/shot-1.webp", "Sunset breaking through clouds over a parking lot", vertical=True),
            Photo("/gallery/shot-2.webp", "A ship crossing a wide river under a cloudy sky", vertical=True),
            Photo("/gallery/shot-3.webp", "A plane taking off against an orange sunset", vertical=True),
            Photo("/gallery/shot-4.webp", "A cat resting on a blue-painted step", vertical=True),
            Photo("/gallery/shot-5.webp", "A rock ledge under a blue summer sky", vertical=True),
            Photo("/gallery/shot-6.webp", "A blue-painted alley with stairs and market stalls", vertical=True),
        ],
    ),
]
