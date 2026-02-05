from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserBase(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    email: EmailStr = Field(max_length=120)


class UserCreate(UserBase):
    pass


class UserRespose(UserBase):
    model_config = ConfigDict(
        from_attributes=True,
    )
    id: int
    image_file: str | None
    image_path: str  # from_attributes=True lets pydantic read properties as well.


class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content: str = Field(min_length=1)


class PostCreate(PostBase):
    user_id: int  # TEMPORARY


class PostResponse(PostBase):
    model_config = ConfigDict(
        from_attributes=True,
    )  # Can read data from attributes and not just dictionaries

    id: int
    user_id: int
    date_posted: datetime
    author: UserRespose  # When create post returns a response and it is serailzed by this "PostResponse" pydantic model. It accessed post.author and sqlalchemy automatically loaded related user data.
