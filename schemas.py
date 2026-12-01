
from pydantic import BaseModel
from typing import Any, Literal


class FileGenerationRequest(BaseModel):
    filename: str
    format: Literal["csv", "excel", "pdf"]
    data: list[dict[str, Any]]
