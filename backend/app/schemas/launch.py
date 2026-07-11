from typing import Optional

from pydantic import BaseModel, Field


class LaunchAnalysisRequest(BaseModel):
    organisation: str = Field(min_length=1)
    rocket_name: str = Field(min_length=1)
    location: str = Field(min_length=1)
    launch_date: str = Field(min_length=1)

    price: Optional[float] = None