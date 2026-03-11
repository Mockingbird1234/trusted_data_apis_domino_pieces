from pydantic import BaseModel, Field


class InputModel(BaseModel):
    pass


class OutputModel(BaseModel):
    dog_fact: str = Field(
        default="",
        description='随机狗狗趣闻'
    )
