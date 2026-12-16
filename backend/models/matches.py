from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class MatchData(SQLModel, table=True):
    __tablename__ = "matches"

    id: Optional[int] = Field(default=None, primary_key=True)
    date: datetime  # UTC (naive)
    amount_problems_solved: int
    user_id: Optional[int] = Field(default=None, foreign_key="user.id", index=True)
