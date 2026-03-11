from pydantic import BaseModel, Field


class InputModel(BaseModel):
    return_string: bool = Field(
        default=True,
        description='以base64编码字符串返回图像',
        json_schema_extra={"title": "返回base64字符串"}
    )
    return_file: bool = Field(
        default=False,
        description='返回图像文件',
        json_schema_extra={"title": "返回图像文件"}
    )
    return_url: bool = Field(
        default=False,
        description='返回图像URL',
        json_schema_extra={"title": "返回图像URL"}
    )


class OutputModel(BaseModel):
    image_base64_string: str = Field(
        default=None,
        description='base64编码的图像字符串'
    )
    image_file_path: str = Field(
        default=None,
        description='图像文件路径'
    )
    image_url: str = Field(
        default=None,
        description='图像URL'
    )
