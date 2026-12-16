from typing import Optional

from sqlalchemy import Column, Text
from sqlmodel import Field, SQLModel


class Problem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    # TEXT: con VARCHAR(255) (el valor por defecto de SQLModel en MySQL) los test cases largos no caben
    description: Optional[str] = Field(default=None, sa_column=Column(Text))
    examples: Optional[str] = Field(default=None, sa_column=Column(Text))
    test_cases: Optional[str] = Field(default=None, sa_column=Column(Text))
    function: Optional[str] = None
