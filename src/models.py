from pydantic import BaseModel, StringConstraints, field_validator
from typing import Literal, Any
from typing import Annotated

NonEmptyStr = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1),
]

class ParamType(BaseModel):
    type: Literal["number", "string", "boolean", "integer"]


class Func(BaseModel):
    name: NonEmptyStr
    description: str
    parameters: dict[NonEmptyStr, ParamType]
    returns: ParamType


class Prompt(BaseModel):
    prompt: str

    @field_validator("prompt")
    @classmethod
    def check_prompt(cls, value: str):
        cleaned = value.strip()
        if len(cleaned) < 1:
            raise ValueError("Empty prompt")
        return value



class Output(BaseModel):
    prompt: str
    name: str
    parameters: dict[NonEmptyStr, Any]
