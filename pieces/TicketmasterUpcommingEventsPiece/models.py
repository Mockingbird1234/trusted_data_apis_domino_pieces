from pydantic import BaseModel, Field
from datetime import date


class InputModel(BaseModel):
    max_number_of_events: int = Field(
        default=10,
        description='返回的最大活动数量',
        ge=1,
        le=100,
        json_schema_extra={"title": "最大活动数量"}
    )
    keyword: str = Field(
        default=None,
        description='搜索关键词',
        json_schema_extra={"title": "搜索关键词"}
    )
    end_date: date = Field(
        default=None,
        description='搜索结束日期。必须是未来日期',
        json_schema_extra={"title": "搜索结束日期"}
    )
    city: str = Field(
        default=None,
        description='搜索城市',
        json_schema_extra={"title": "搜索城市"}
    )
    country_code: str = Field(
        default=None,
        description='搜索国家代码。必须是有效的ISO 3166-1 alpha-2代码',
        min_length=2,
        max_length=2,
        json_schema_extra={"title": "搜索国家代码"}
    )


class EventObjectType(BaseModel):
    name: str = Field(
        description='活动名称'
    )
    event_date: date = Field(
        description='活动日期'
    )
    event_location: str = Field(
        description='活动地点'
    )
    classification: str = Field(
        default=None,
        description='活动分类'
    )
    url: str = Field(
        default=None,
        description='活动URL'
    )
    image_url: str = Field(
        default=None,
        description='活动图片URL'
    )


class OutputModel(BaseModel):
    events: list[EventObjectType] = Field(
        description='活动列表'
    )
    results_formatted: str = Field(
        description='格式化的结果文本'
    )


class SecretsModel(BaseModel):
    TICKETMASTER_API_KEY: str = Field(
        description="Ticketmaster API密钥"
    )
