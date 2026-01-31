# FFmpeg command construction & excecution

# engine/ffmpeg_adapter.py

import subprocess
from pathlib import Path
from config import settings
from core.exceptions import RenderError

class FFmpegAdapter:

    @staticmethod
    def create_video(
        image_path: Path,
        audio_path: Path,
        output_path: Path
    ) -> None:
    
        cmd = [
            "ffmpeg",
            "-y",
        
            # image as video source
            "-loop", "1",
            "-framerate", str(settings.FPS),
            "-i", str(image_path),
        
            # audio
            "-i", str(audio_path),
        
            # video processing: pad ONLY if needed
            "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2",
        
            # video encoding
            "-c:v", settings.VIDEO_CODEC,
            "-tune", "stillimage",
            "-pix_fmt", settings.PIXEL_FORMAT,
            "-preset", settings.PRESET,
            "-crf", str(settings.CRF),
        
            # audio encoding
            "-c:a", settings.AUDIO_CODEC,
        
            # stop when audio ends
            "-shortest",
        
            # output
            str(output_path)
        ]
       


        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text = True
        )

        if result.returncode != 0:
            raise RenderError(result.stderr)