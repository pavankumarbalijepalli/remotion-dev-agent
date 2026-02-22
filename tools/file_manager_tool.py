from __future__ import annotations

import shutil
from pathlib import Path


class FileManagerTool:
    """Persist rendered assets using timestamp-based names inside script folder."""

    def __init__(self, script_path: Path) -> None:
        self.script_path = script_path
        self.animations_dir = self.script_path.parent / "animations"
        self.animations_dir.mkdir(parents=True, exist_ok=True)

    def save(self, timestamp: float, video_path: str) -> str:
        filename = f"{timestamp:.1f}.mp4"
        destination = self.animations_dir / filename
        shutil.copyfile(video_path, destination)
        return str(destination)
