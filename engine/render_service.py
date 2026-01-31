# FFmpeg-based video renderng (single respnsibility)

# engine/render_service.py
from pathlib import Path
from engine.audio_service import AudioService
from engine.image_service import ImageService
from engine.ffmpeg_adapter import FFmpegAdapter
from core.models import RenderJob


class RenderService:

    @staticmethod
    def render(job: RenderJob) -> Path:
        output_dir = job.output_dir
        output_dir.mkdir(parents=True, exist_ok=True)

        temp_image = output_dir / ".tmp_prepared.jpg"
        output_video = output_dir / "output.mp4"

        try:
            ImageService.prepare_image(job.image.path, temp_image)

            FFmpegAdapter.create_video(
                image_path=temp_image,
                audio_path=job.audio.path,
                output_path=output_video
            )

            return output_video

        finally:
            if temp_image.exists():
                temp_image.unlink()
