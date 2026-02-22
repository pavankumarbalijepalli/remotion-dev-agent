from __future__ import annotations

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from models.animation_moment import AnimationMoment


class _PlanResponse(BaseModel):
    animation_type: str = Field(..., min_length=1)
    visual_goal: str = Field(..., min_length=1)


class AnimationPlannerAgent:
    """Use an LLM to map intent and context to animation strategy."""

    def __init__(self, llm) -> None:
        self.llm = llm
        self.parser = PydanticOutputParser(pydantic_object=_PlanResponse)
        self.prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are an animation planner. Map intent and script context into an animation_type and visual_goal. "
                    "Prefer these mappings unless context strongly suggests otherwise: "
                    "process->flow, analogy->morph, comparison->split, emphasis->zoom, growth->graph, sequence->step, transformation->metamorphosis.",
                ),
                (
                    "user",
                    "Timestamp: {timestamp}\nIntent: {intent}\nScript segment: {script_segment}\n\n"
                    "Return JSON matching:\n{format_instructions}",
                ),
            ]
        )

    def run(self, moment: AnimationMoment) -> AnimationMoment:
        chain = self.prompt | self.llm | self.parser
        response = chain.invoke(
            {
                "timestamp": moment.timestamp,
                "intent": moment.intent,
                "script_segment": moment.script_segment,
                "format_instructions": self.parser.get_format_instructions(),
            }
        )
        moment.animation_type = response.animation_type
        moment.visual_goal = response.visual_goal
        return moment
