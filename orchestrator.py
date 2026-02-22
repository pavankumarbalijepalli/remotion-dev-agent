from __future__ import annotations

import logging
from pathlib import Path
from typing import List

from agents.animation_generator_agent import AnimationGeneratorAgent
from agents.animation_planner_agent import AnimationPlannerAgent
from agents.llm_factory import build_default_llm
from agents.prompt_director_agent import PromptDirectorAgent
from agents.script_analyzer_agent import ScriptAnalyzerAgent
from models.animation_moment import AnimationMoment
from tools.animation_generator_tool import GenerateAnimationTool
from tools.file_manager_tool import FileManagerTool
from tools.render_tool import RenderTool

logger = logging.getLogger(__name__)


class AnimationOrchestrator:
    """Coordinates end-to-end script to timestamped animation assets pipeline."""

    def __init__(self, script_path: Path) -> None:
        self.script_path = script_path
        llm = build_default_llm()

        self.script_analyzer = ScriptAnalyzerAgent(llm=llm)
        self.planner = AnimationPlannerAgent(llm=llm)
        self.prompt_director = PromptDirectorAgent(llm=llm)

        workspace = self.script_path.parent
        animation_tool = GenerateAnimationTool(workspace=workspace)
        self.animation_generator = AnimationGeneratorAgent(llm=llm, animation_tool=animation_tool)
        self.renderer = RenderTool(workspace=workspace)
        self.file_manager = FileManagerTool(script_path=script_path)

    def run(self) -> List[AnimationMoment]:
        script_text = self.script_path.read_text(encoding="utf-8")
        moments = self.script_analyzer.run(script_text)
        logger.info("Found %d animation moments", len(moments))

        processed: List[AnimationMoment] = []
        for moment in moments:
            logger.info("Processing moment @ %.1fs", moment.timestamp)
            moment = self.planner.run(moment)
            moment = self.prompt_director.run(moment)

            raw_asset = self.animation_generator.run(moment)
            rendered = self.renderer.run(raw_asset, animation_type=moment.animation_type)

            saved_path = self.file_manager.save(moment.timestamp, rendered)
            moment.asset_path = saved_path
            processed.append(moment)
            logger.info("Saved animation -> %s", saved_path)

        return processed
