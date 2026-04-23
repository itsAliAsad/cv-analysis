from pathlib import Path
from PIL import Image, ImageFile

ImageFile.LOAD_TRUNCATED_IMAGES = True

_FORMAT_MAP = {
    ".jpg": "jpeg", ".jpeg": "jpeg",
    ".png": "png", ".gif": "gif", ".webp": "webp",
}


def get_image_format(image_path: str) -> str:
    return _FORMAT_MAP.get(Path(image_path).suffix.lower(), "jpeg")


def load_image_bytes(image_path: str, max_side: int) -> tuple[bytes, str]:
    """Returns (resized_bytes, format). Resizes in-memory — no temp files."""
    img = Image.open(image_path).convert("RGB")
    w, h = img.size
    if max(w, h) > max_side:
        scale = max_side / max(w, h)
        img = img.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
        print(f"[image] resized {w}x{h} → {img.size[0]}x{img.size[1]}")

    import io
    buf = io.BytesIO()
    fmt = get_image_format(image_path)
    pil_fmt = "JPEG" if fmt == "jpeg" else fmt.upper()
    img.save(buf, format=pil_fmt)
    img.close()
    return buf.getvalue(), fmt
