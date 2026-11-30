
from pydantic import BaseModel, Field
from typing import List


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)


class MovieCreate(BaseModel):
    title: str
    genres: str


class RatingInput(BaseModel):
    movieId: int
    rating: float = Field(ge=0.5, le=5.0)


class PreferencesUpdate(BaseModel):
    ratings: List[RatingInput]
