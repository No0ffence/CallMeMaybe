from pydantic import BaseModel
from typing import Literal, Any

    
class ParamType(BaseModel):
    type: Literal["number", "string", "boolean", "integer"]


class Func(BaseModel):
    name: str
    description: str
    parameters: dict[str, ParamType]
    returns: ParamType


class Prompt(BaseModel):
    prompt: str


class Output(BaseModel):
    prompt: str
    name: str
    parameters: dict[str, Any]
