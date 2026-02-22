from __future__ import annotations

from pathlib import Path
from uuid import uuid4


class GenerateAnimationTool:
    """Stub animation generation tool; replace with external providers later."""

    def __init__(self, workspace: Path) -> None:
        self.workspace = workspace
        self.tmp_dir = self.workspace / ".tmp_assets"
        self.tmp_dir.mkdir(parents=True, exist_ok=True)

    def run(self, prompt: str) -> str:
        output = self.tmp_dir / f"raw_{uuid4().hex}.mp4"
        output.write_text(f"RAW_ANIMATION_STUB\nPROMPT:{prompt}\n", encoding="utf-8")
        return str(output)
