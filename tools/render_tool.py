from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path
from uuid import uuid4


class RenderTool:
    """Render animation assets through Remotion CLI."""

    def __init__(self, workspace: Path) -> None:
        self.workspace = workspace
        self.tmp_dir = self.workspace / ".tmp_renders"
        self.tmp_dir.mkdir(parents=True, exist_ok=True)
        self.remotion_dir = self.workspace / "remotion"

    def run(self, asset: str, animation_type: str = "flow") -> str:
        source = Path(asset)
        prompt = "Generated animation"
        if source.exists():
            payload = source.read_text(encoding="utf-8")
            if "PROMPT:" in payload:
                prompt = payload.split("PROMPT:", maxsplit=1)[1].strip()

        output = self.tmp_dir / f"rendered_{uuid4().hex}.mp4"
        props_file = self.tmp_dir / f"props_{uuid4().hex}.json"
        props_file.write_text(
            json.dumps(
                {
                    "prompt": prompt,
                    "animationType": animation_type,
                }
            ),
            encoding="utf-8",
        )

        if not self.remotion_dir.exists():
            raise FileNotFoundError("Remotion project not found at ./remotion")

        npm_available = shutil.which("npm")
        if not npm_available:
            raise RuntimeError("npm is required to run Remotion rendering")

        command = [
            npm_available,
            "exec",
            "--yes",
            "remotion",
            "render",
            "src/index.tsx",
            "Animation",
            str(output),
            "--props",
            str(props_file),
        ]

        subprocess.run(
            command,
            cwd=self.remotion_dir,
            check=True,
            text=True,
            capture_output=True,
        )

        return str(output)
