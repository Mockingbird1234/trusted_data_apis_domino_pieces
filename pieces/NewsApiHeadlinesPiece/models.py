from pydantic import BaseModel, Field
from typing import List
from enum import Enum


class CategoryType(str, Enum):
    business = "business"
    entertainment = "entertainment"
    general = "general"
    health = "health"
    science = "science"
    sports = "sports"
    technology = "technology"


class CountryType(str, Enum):
    all = "all"
    ae = "ae"
    ar = "ar"
    at = "at"
    au = "au"
    be = "be"
    bg = "bg"
    br = "br"
    ca = "ca"
    ch = "ch"
    cn = "cn"
    co = "co"
    cu = "cu"
    cz = "cz"
    de = "de"
    eg = "eg"
    fr = "fr"
    gb = "gb"
    gr = "gr"
    hk = "hk"
    hu = "hu"
    id = "id"
    ie = "ie"
    il = "il"
    in_ = "in"
    it = "it"
    jp = "jp"
    kr = "kr"
    lt = "lt"
    lv = "lv"
    ma = "ma"
    mx = "mx"
    my = "my"
    ng = "ng"
    nl = "nl"
    no = "no"
    nz = "nz"
    ph = "ph"
    pl = "pl"
    pt = "pt"
    ro = "ro"
    rs = "rs"
    ru = "ru"
    sa = "sa"
    se = "se"
    sg = "sg"
    si = "si"
    sk = "sk"
    th = "th"
    tr = "tr"
    tw = "tw"
    ua = "ua"
    us = "us"
    ve = "ve"
    za = "za"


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


class InputModel(BaseModel):
    query: str = Field(
        description="搜索查询关键词",
        json_schema_extra={"title": "搜索查询关键词"}
    )
    category: CategoryType = Field(
        default=CategoryType.general,
        description="分类过滤。选项有：`business`（商业）、`entertainment`（娱乐）、`general`（综合）、`health`（健康）、`science`（科学）、`sports`（体育）、`technology`（科技）",
        json_schema_extra={"title": "分类过滤"}
    )
    country: CountryType = Field(
        default=CountryType.all,
        description="国家过滤。选项有：`all`（全部）、`ae`、`ar`、`at`、`au`、`be`、`bg`、`br`、`ca`、`ch`、`cn`、`co`、`cu`、`cz`、`de`、`eg`、`fr`、`gb`、`gr`、`hk`、`hu`、`id`、`ie`、`il`、`in`、`it`、`jp`、`kr`、`lt`、`lv`、`ma`、`mx`、`my`、`ng`、`nl`、`no`、`nz`、`ph`、`pl`、`pt`、`ro`、`rs`、`ru`、`sa`、`se`、`sg`、`si`、`sk`、`th`、`tr`、`tw`、`ua`、`us`、`ve`、`za`",
        json_schema_extra={"title": "国家过滤"}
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


class OutputModel(BaseModel):
    message: str = Field(description="输出日志消息")
    articles: List[ArticleModel] = Field(description="文章列表")


class SecretsModel(BaseModel):
    NEWSAPI_API_KEY: str = Field(description="News API密钥")
