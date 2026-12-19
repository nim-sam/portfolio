"""Read media straight from folders under assets/ (at compile time).

Content points at a folder (e.g. ``"projects/morse32"``) instead of listing
files one by one. Every image or video in it is picked up, with its size read
from the file. An optional ``captions.txt`` in the folder sets each file's
description and the order they appear in:

    # comments and blank lines are ignored
    boards.webp: The two STM32 nodes side by side
    receiver-closeup.webp: Close-up of the ultrasonic sensor

Files it lists come first, in that order; the rest follow by filename, with a
description made from the filename ("receiver-closeup" -> "Receiver closeup").
A video's poster is the image named ``<video name>-poster`` next to it.
"""

import re
from dataclasses import dataclass
from functools import cache
from pathlib import Path

from PIL import Image

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"
CAPTIONS_FILE = "captions.txt"
IMAGE_EXTENSIONS = {".webp", ".png", ".jpg", ".jpeg", ".gif", ".avif"}
VIDEO_EXTENSIONS = {".mp4", ".webm", ".mov"}
POSTER_SUFFIX = "-poster"


@dataclass(frozen=True)
class AssetFile:
    url: str  # path the browser requests, e.g. "/projects/morse32/boards.webp"
    alt: str
    width: int | None  # None if unknown (a video without a poster)
    height: int | None
    is_video: bool = False
    poster: str | None = None  # url of a video's still frame

    @property
    def aspect(self) -> str | None:
        """ "width/height", or None if the size is unknown."""
        return f"{self.width}/{self.height}" if self.width and self.height else None

    @property
    def vertical(self) -> bool:
        return bool(self.width and self.height and self.height > self.width)


def _alt_from_name(stem: str) -> str:
    words = re.sub(r"^\d+[-_ ]*", "", stem)  # drop an ordering prefix like "01-"
    words = re.sub(r"[-_]+", " ", words).strip()
    return words[:1].upper() + words[1:]


def _read_captions(folder: Path) -> dict[str, str]:
    path = folder / CAPTIONS_FILE
    if not path.exists():
        return {}
    captions = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        name, text = line.split(":", 1)
        captions[name.strip()] = text.strip()
    return captions  # dicts keep insertion order: the listed order


def _size(path: Path) -> tuple[int, int]:
    with Image.open(path) as image:
        return image.size


@cache
def folder_media(folder: str) -> tuple[AssetFile, ...]:
    """Images and videos in ``assets/<folder>``, in caption order then by name."""
    directory = ASSETS_DIR / folder
    if not directory.is_dir():
        raise FileNotFoundError(f"No media folder at assets/{folder}")

    files = {p.name: p for p in directory.iterdir() if p.is_file()}
    is_image = lambda p: p.suffix.lower() in IMAGE_EXTENSIONS  # noqa: E731
    is_video = lambda p: p.suffix.lower() in VIDEO_EXTENSIONS  # noqa: E731
    posters = {
        p.stem[: -len(POSTER_SUFFIX)]: p
        for p in files.values()
        if is_image(p) and p.stem.endswith(POSTER_SUFFIX)
    }
    shown = [
        p
        for p in files.values()
        if is_video(p) or (is_image(p) and p not in posters.values())
    ]

    captions = _read_captions(directory)
    listed = [files[name] for name in captions if name in files and files[name] in shown]
    rest = sorted((p for p in shown if p not in listed), key=lambda p: p.name.lower())

    url = lambda p: f"/{folder}/{p.name}"  # noqa: E731
    media = []
    for p in listed + rest:
        alt = captions.get(p.name) or _alt_from_name(p.stem)
        if is_video(p):
            poster = posters.get(p.stem)
            w, h = _size(poster) if poster else (None, None)
            media.append(AssetFile(url(p), alt, w, h, is_video=True, poster=url(poster) if poster else None))
        else:
            media.append(AssetFile(url(p), alt, *_size(p)))
    return tuple(media)
