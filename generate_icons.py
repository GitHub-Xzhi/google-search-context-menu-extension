from pathlib import Path
from collections import deque

from PIL import Image

SIZES = [16, 48, 128]
SOURCE_NAME = '谷歌图标.png'
PADDING_RATIO = 0.08
WHITE_THRESHOLD = 245


def is_background_pixel(pixel: tuple[int, int, int, int]) -> bool:
    red, green, blue, alpha = pixel
    return alpha > 0 and red >= WHITE_THRESHOLD and green >= WHITE_THRESHOLD and blue >= WHITE_THRESHOLD


def make_background_transparent(source: Image.Image) -> Image.Image:
    image = source.copy()
    pixels = image.load()
    width, height = image.size
    queue = deque()
    visited = set()

    for x in range(width):
        queue.append((x, 0))
        queue.append((x, height - 1))
    for y in range(height):
        queue.append((0, y))
        queue.append((width - 1, y))

    while queue:
        x, y = queue.popleft()
        if (x, y) in visited:
            continue
        visited.add((x, y))

        if not is_background_pixel(pixels[x, y]):
            continue

        pixels[x, y] = (255, 255, 255, 0)

        if x > 0:
            queue.append((x - 1, y))
        if x < width - 1:
            queue.append((x + 1, y))
        if y > 0:
            queue.append((x, y - 1))
        if y < height - 1:
            queue.append((x, y + 1))

    bbox = image.getbbox()
    if bbox:
        return image.crop(bbox)
    return image


def resize_icon(source: Image.Image, size: int) -> Image.Image:
    canvas = Image.new('RGBA', (size, size), (0, 0, 0, 0))

    inset = max(1, round(size * PADDING_RATIO))
    target_size = max(1, size - inset * 2)

    resized = source.resize((target_size, target_size), Image.Resampling.LANCZOS)
    offset = ((size - target_size) // 2, (size - target_size) // 2)
    canvas.paste(resized, offset, resized)
    return canvas


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    source_path = base_dir / SOURCE_NAME

    with Image.open(source_path) as image:
        source = make_background_transparent(image.convert('RGBA'))

    for size in SIZES:
        icon = resize_icon(source, size)
        icon.save(base_dir / f'icon{size}.png')


if __name__ == '__main__':
    main()
