# image resize, compression, normalization

# engine/image_service.py
from PIL import Image
from pathlib import Path
from config import settings


class ImageService:

    @staticmethod
    def prepare_image(input_path: Path, output_path: Path) -> None:
        with Image.open(input_path) as img:
            img = img.convert("RGB")
            img.save(
                output_path,
                format="JPEG",
                quality=settings.IMAGE_QUALITY,
                optimize=True
            )
