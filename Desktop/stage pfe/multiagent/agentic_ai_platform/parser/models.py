from pydantic import BaseModel
from typing import List, Optional

class ToolSpec(BaseModel):
    name: str
    type: str
    source: Optional[str] = None
    endpoint: Optional[str] = None

class ModelSpec(BaseModel):
    provider: str
    name: str
    temperature: float

class MemorySpec(BaseModel):
    type: str
    k: int

class PromptSpec(BaseModel):
    system: str
    user: str

class AgentSpec(BaseModel):
    id: str
    role: str
    model: ModelSpec
    memory: MemorySpec
    tools: List[ToolSpec]
    prompt: PromptSpec

class SystemSpec(BaseModel):
    version: str
    metadata: dict
    agents: List[AgentSpec]
    guardrails: dict
