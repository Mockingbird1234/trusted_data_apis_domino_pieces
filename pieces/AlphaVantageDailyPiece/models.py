from pydantic import BaseModel, Field
from enum import Enum


class OutputSizeTypes(str, Enum):
    compact = "compact"
    full = "full"


class InputModel(BaseModel):
    symbol: str = Field(
        default="AAPL",
        description="股票代码",
        json_schema_extra={"title": "股票代码"}
    )
    output_size: OutputSizeTypes = Field(
        default=OutputSizeTypes.compact,
        description="输出数据的大小。选项有 `compact`（100个数据点）和 full（完整长度数据）。默认为 `compact`。",
        json_schema_extra={"title": "输出数据大小"}
    )
    max_data_points: int = Field(
        default=-1,
        description="返回的最大数据点数。默认为-1，返回所有数据点。",
        json_schema_extra={"title": "最大数据点数"}
    )


class OutputModel(BaseModel):
    data_file_path: str = Field(
        default="",
        description='数据文件路径'
    )


class SecretsModel(BaseModel):
    ALPHA_VANTAGE_API_KEY: str = Field(
        description="Alpha Vantage数据API的密钥"
    )
