from pydantic import BaseModel, Field
from enum import Enum


class LocationTypes(str, Enum):
    RANDOM = "random"
    AMERICA = "America"
    ATLANTIC_OCEAN = "Atlantic Ocean"
    AFRICA = "Africa"
    ASIA = "Asia"
    PACIFIC_OCEAN = "Pacific Ocean"


class InputModel(BaseModel):
    location: LocationTypes = Field(
        default=LocationTypes.RANDOM,
        description="检索以此位置为中心的图像",
        json_schema_extra={"title": "位置"}
    )


class OutputModel(BaseModel):
    image_url: str = Field(
        default=None,
        description='图像URL'
    )
    image_base64_string: str = Field(
        default=None,
        description='base64编码的图像字符串'
    )
    image_file_path: str = Field(
        default=None,
        description='图像文件路径'
    )


class SecretsModel(BaseModel):
    NASA_API_KEY: str = Field(
        default="DEMO_KEY",
        description="NASA地球图像API的密钥"
    )
