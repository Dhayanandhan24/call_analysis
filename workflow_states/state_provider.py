from typing import TypedDict
from pydantic import Field
from response_models.model_provider import CallAnalysis

class CallAnalysisState(TypedDict):
    transcript:str = Field(default="")
    analysis: CallAnalysis