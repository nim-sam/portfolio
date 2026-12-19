"""Charms laid around the hero like objects on a desk, on an oval ring.

Every image in assets/charms/ becomes a charm (cutouts with transparent
backgrounds look best). The first half go down the left side of the ring and
the rest down the right side, top to bottom, spaced evenly so they frame the
centered content; assets/charms/captions.txt sets their order and
descriptions. Sizes and tilts cycle through the lists below.
"""

import math

from portfolio.data.models import Charm
from portfolio.utils.assets import folder_media

FOLDER = "charms"

# The ring, as shares of the screen width (x) and the hero's height (y).
CENTER_X, CENTER_Y = 50.0, 50.0
RADIUS_X, RADIUS_Y = 41.0, 70.0
SPREAD = 60  # degrees covered by each side's column of charms, top to bottom

SIZES = [104, 132, 112, 110, 128, 100]  # px, cycled
TILTS = [-10, 5, -6, 9, -8, 12]  # degrees, cycled


def _side_angles(count: int, middle: float) -> list[float]:
    """``count`` angles spread evenly over SPREAD around ``middle``, top first.

    Angles run counter-clockwise from the right (0°), so going down the left
    side (180°) means increasing angles and going down the right side
    decreasing ones.
    """
    if count == 1:
        return [middle]
    down = 1 if middle == 180 else -1
    top = middle - down * SPREAD / 2
    step = SPREAD / (count - 1)
    return [top + down * step * i for i in range(count)]


def _ring(count: int) -> list[float]:
    left = (count + 1) // 2
    return _side_angles(left, 180) + _side_angles(count - left, 0)


def _charms() -> list[Charm]:
    files = folder_media(FOLDER)
    charms = []
    for i, (f, angle) in enumerate(zip(files, _ring(len(files)))):
        a = math.radians(angle)
        charms.append(
            Charm(
                src=f.url,
                alt=f.alt,
                x=f"{CENTER_X + RADIUS_X * math.cos(a):.1f}%",
                y=f"{CENTER_Y - RADIUS_Y * math.sin(a):.1f}%",
                size=SIZES[i % len(SIZES)],
                rotate=TILTS[i % len(TILTS)],
            )
        )
    return charms


CHARMS = _charms()
