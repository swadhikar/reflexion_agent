from typing import TypedDict
from pydantic import BaseModel, Field


class EvaluationResult(BaseModel):
    accuracy_score: int = Field(..., description="A score from 1 to 5 for accuracy.")
    relevance_score: int = Field(..., description="A score from 1 to 5 for relevance.")
    clarity_score: int = Field(..., description="A score from 1 to 5 for clarity.")
    conciseness_score: int = Field(..., description="A score from 1 to 5 for conciseness.")
    reasoning: str = Field(..., description="The detailed reasoning for the given scores.")


class ReflexionAddressState(TypedDict):
    address: str
    prompt: str
    generation: str
    feedback: str
    final_generation: str
    generation_score: float
    iterations: int
    max_iterations: int
    desired_score: float
