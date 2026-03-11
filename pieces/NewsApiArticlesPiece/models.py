from pydantic import BaseModel, Field
from typing import List
from enum import Enum
from datetime import date


class LanguageType(str, Enum):
    ar = "ar"
    de = "de"
    en = "en"
    es = "es"
    fr = "fr"
    he = "he"
    it = "it"
    nl = "nl"
    no = "no"
    pt = "pt"
    ru = "ru"
    sv = "sv"
    ud = "ud"
    zh = "zh"


class SortByType(str, Enum):
    relevancy = "relevancy"
    popularity = "popularity"
    publishedAt = "publishedAt"


class InputModel(BaseModel):
    query: str = Field(
        description="搜索查询关键词",
        json_schema_extra={"title": "搜索查询关键词"}
    )
    from_date: date = Field(
        default="2023-11-01",
        description="起始日期",
        json_schema_extra={"title": "起始日期"}
    )
    to_date: date = Field(
        default="2023-11-06",
        description="结束日期",
        json_schema_extra={"title": "结束日期"}
    )
    sort_by: SortByType = Field(
        default=SortByType.relevancy,
        description="排序方式。选项有：`relevancy`（相关性）、`popularity`（热度）、`publishedAt`（发布时间）",
        json_schema_extra={"title": "排序方式"}
    )
    language: LanguageType = Field(
        default=LanguageType.en,
        description="语言过滤。选项有：`ar`、`de`、`en`、`es`、`fr`、`he`、`it`、`nl`、`no`、`pt`、`ru`、`sv`、`ud`、`zh`",
        json_schema_extra={"title": "语言过滤"}
    )
    number_of_results: int = Field(
        default=20,
        ge=1,
        le=100,
        description="返回结果数量",
        json_schema_extra={"title": "返回结果数量"}
    )


class ArticleModel(BaseModel):
    source: str = Field(description="文章来源")
    title: str = Field(description="文章标题")
    author: str = Field(description="文章作者")
    description: str = Field(description="文章描述")
    publishedAt: str = Field(description="文章发布日期（ISO格式）")
    url: str = Field(description="文章URL")
    url_to_image: str = Field(default="", description="文章相关图片")
    content: str = Field(description="文章内容")


class OutputModel(BaseModel):
    message: str = Field(description="输出日志消息")
    articles: List[ArticleModel] = Field(description="文章列表")


class SecretsModel(BaseModel):
    NEWSAPI_API_KEY: str = Field(description="News API密钥")
