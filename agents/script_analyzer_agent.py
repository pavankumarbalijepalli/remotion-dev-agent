from __future__ import annotations

from typing import List

from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

from models.animation_moment import AnimationMoment


class _ScriptAnalyzerMoment(BaseModel):
    timestamp: float = Field(..., ge=0)
    script_segment: str = Field(..., min_length=1)
    intent: str = Field(..., min_length=1)


class _ScriptAnalyzerResponse(BaseModel):
    moments: List[_ScriptAnalyzerMoment]


class ScriptAnalyzerAgent:
    """Use an LLM to extract timestamped, animation-worthy moments from the script."""

    def __init__(self, llm) -> None:
        self.llm = llm
        self.parser = PydanticOutputParser(pydantic_object=_ScriptAnalyzerResponse)
        self.prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a script analysis specialist for motion design. "
                    "Extract only animation-worthy moments from the script. "
                    "If explicit timestamps are present, preserve them. If not, estimate timestamps in seconds. "
                    "Allowed intents: process, analogy, comparison, transformation, emphasis, sequence, growth.",
                ),
                (
                    "user",
                    "Script:\n{script_text}\n\n"
                    "Return JSON that matches this format exactly:\n{format_instructions}",
                ),
            ]
        )

    def run(self, script_text: str) -> List[AnimationMoment]:
        chain = self.prompt | self.llm | self.parser
        response = chain.invoke(
            {
                "script_text": script_text,
                "format_instructions": self.parser.get_format_instructions(),
            }
        )
        return [
            AnimationMoment(
                timestamp=round(moment.timestamp, 1),
                script_segment=moment.script_segment,
                intent=moment.intent,
            )
            for moment in response.moments
        ]
