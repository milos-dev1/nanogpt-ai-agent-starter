"""HTTP request and response schemas."""
from pydantic import BaseModel, Field


class AgentRequest(BaseModel):
    task: str = Field(min_length=2, max_length=2000)


class ActionRecord(BaseModel):
    step: int
    tool: str
    arguments: dict
    observation: str


class AgentResponse(BaseModel):
    answer: str
    actions: list[ActionRecord]
    steps: int
