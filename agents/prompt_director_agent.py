from __future__ import annotations

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from models.animation_moment import AnimationMoment


class _PromptResponse(BaseModel):
    animation_prompt: str = Field(..., min_length=10)


class PromptDirectorAgent:
    """Use an LLM to generate cinematic, production-ready animation prompts."""

    def __init__(self, llm) -> None:
        self.llm = llm
        self.parser = PydanticOutputParser(pydantic_object=_PromptResponse)
        self.prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a cinematic prompt director for animation generation models. "
                    "Create concise, vivid prompts with strong visual composition and motion cues.",
                ),
                (
                    "user",
                    "Intent: {intent}\nAnimation type: {animation_type}\nVisual goal: {visual_goal}\n"
                    "Script segment: {script_segment}\n\n"
                    "Return JSON matching:\n{format_instructions}",
                ),
            ]
        )

    def run(self, moment: AnimationMoment) -> AnimationMoment:
        chain = self.prompt | self.llm | self.parser
        response = chain.invoke(
            {
                "intent": moment.intent,
                "animation_type": moment.animation_type,
                "visual_goal": moment.visual_goal,
                "script_segment": moment.script_segment,
                "format_instructions": self.parser.get_format_instructions(),
            }
        )
        moment.animation_prompt = response.animation_prompt
        return moment
