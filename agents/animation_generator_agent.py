from __future__ import annotations

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from models.animation_moment import AnimationMoment
from tools.animation_generator_tool import GenerateAnimationTool


class _GenerationResponse(BaseModel):
    generation_prompt: str = Field(..., min_length=10)


class AnimationGeneratorAgent:
    """Use an LLM to optimize generation prompt, then call generation tool."""

    def __init__(self, llm, animation_tool: GenerateAnimationTool) -> None:
        self.llm = llm
        self.animation_tool = animation_tool
        self.parser = PydanticOutputParser(pydantic_object=_GenerationResponse)
        self.prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are an animation generation director. Refine prompts for quality, motion clarity, and visual consistency.",
                ),
                (
                    "user",
                    "Original animation prompt:\n{animation_prompt}\n\n"
                    "Return JSON matching:\n{format_instructions}",
                ),
            ]
        )

    def run(self, moment: AnimationMoment) -> str:
        chain = self.prompt | self.llm | self.parser
        response = chain.invoke(
            {
                "animation_prompt": moment.animation_prompt,
                "format_instructions": self.parser.get_format_instructions(),
            }
        )
        return self.animation_tool.run(response.generation_prompt)
