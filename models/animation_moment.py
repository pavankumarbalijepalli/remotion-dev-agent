from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field


class AnimationMoment(BaseModel):
    """Data contract used across all animation extraction agents."""

    timestamp: float = Field(..., ge=0)
    script_segment: str = Field(..., min_length=1)
    intent: str = Field(..., min_length=1)
    animation_type: str = ""
    visual_goal: str = ""
    animation_prompt: str = ""
    asset_path: Optional[str] = None
