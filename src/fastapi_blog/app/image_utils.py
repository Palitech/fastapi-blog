import uuid
from io import BytesIO

from PIL import Image, ImageOps, UnidentifiedImageError

from fastapi_blog.app.config import MEDIA_DIR

PROFILE_PICS_DIR = MEDIA_DIR / "profile_pics"


def _decode_profile_image(content: bytes) -> Image.Image:
    with Image.open(BytesIO(content)) as original:
        img = ImageOps.exif_transpose(original)

        # Scale 16-bit grayscale down to 8-bit. Converting it directly turns it white
        if img.mode.startswith("I;16"):
            img = img.point(lambda value: value * (1 / 256)).convert("L")

        # JPEG can't store every mode, such as transparency or a color palette
        if img.mode != "RGB":
            img = img.convert("RGB")

        return ImageOps.fit(img, (300, 300), method=Image.Resampling.LANCZOS)


def process_profile_image(content: bytes) -> str:
    # Pillow raises different errors for damaged and oversized images. Only decoding
    # is covered, so a problem saving the file still shows up as a server error
    try:
        img = _decode_profile_image(content)
    except (OSError, SyntaxError, ValueError, Image.DecompressionBombError) as err:
        raise UnidentifiedImageError("Could not read the image") from err

    filename = f"{uuid.uuid4().hex}.jpg"
    PROFILE_PICS_DIR.mkdir(parents=True, exist_ok=True)
    img.save(PROFILE_PICS_DIR / filename, "JPEG", quality=85, optimize=True)

    return filename


def delete_profile_image(filename: str | None) -> None:
    if filename is None:
        return

    filepath = PROFILE_PICS_DIR / filename
    if filepath.exists():
        filepath.unlink()
