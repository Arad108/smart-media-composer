# Audio duration, validation, normalization

# engine/audio_service.py
from pydub import AudioSegment
from pathlib import Path

class AudioService :

    @staticmethod
    def get_duration_seconds(audio_path: Path) -> float:
        audio = AudioSegment.from_file(audio_path)
        return len(audio) / 1000.0