from datetime import datetime, timezone
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_serializer

import config


class GoogleAuthRequest(BaseModel):
    code: str = Field(min_length=1, max_length=2048)
    redirect_uri: str = Field(min_length=1, max_length=512)


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str
    email: str


class ProblemPublic(BaseModel):
    """Lo que ve el cliente. Los test cases se quedan en el servidor."""
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    description: Optional[str] = None
    examples: Optional[str] = None
    function: Optional[str] = None


class MatchResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    user_id: int
    date: datetime
    amount_problems_solved: int

    @field_serializer("date")
    def _utc_iso(self, value: datetime) -> str:
        # Las fechas se guardan en UTC sin zona; se envían con "Z" para que el navegador las convierta bien.
        if value.tzinfo is None:
            value = value.replace(tzinfo=timezone.utc)
        return value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


class SubmitCodeData(BaseModel):
    problem_id: int
    code: str = Field(min_length=1)

    def too_long(self) -> bool:
        return len(self.code) > config.MAX_CODE_LENGTH
