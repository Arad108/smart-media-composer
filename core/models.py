# Data Models (AudioInput, ImageInput, RenderJob)

# core/models.py
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AudioInput:
    path: Path


@dataclass(frozen=True)
class ImageInput:
    path: Path


@dataclass(frozen=True)
class RenderJob:
    audio: AudioInput
    image: ImageInput
    output_dir: Path
