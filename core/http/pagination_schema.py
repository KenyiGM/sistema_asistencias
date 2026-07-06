from pydantic import BaseModel, Field
from typing import Literal


class PaginationBase(BaseModel):
    limit: int = Field(100, gt=0, le=100)
    offset: int = Field(0, ge=0)
    order_by: Literal["creado_en", "actualizado_en"] = "creado_en"
    search: str = None
    page: int = Field(1, gt=0)
    total_page: int = Field(1, gt=0)
