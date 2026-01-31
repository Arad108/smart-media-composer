# Orchestrates the workflow (UI -> Engine)

from pathlib import Path
from core.models import AudioInput, ImageInput, RenderJob
from core.exceptions import ValidationError
from engine.render_service import RenderService

class AppController:

    @staticmethod
    def generate_video(audio_path: str, image_path: str, output_dir: str) -> Path:
        audio = Path(audio_path)
        image = Path(image_path)
        output = Path(output_dir)

        if not audio.exists() :
            raise ValidationError("Audio file not found")
        
        if not image.exists():
            raise ValidationError("image file not found")
        
        job = RenderJob(
            audio = AudioInput(audio),
            image = ImageInput(image),
            output_dir = output
        )

        return RenderService.render(job)