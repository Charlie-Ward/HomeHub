from datetime import date

from pydantic import BaseModel


class BinCollectionResponse(BaseModel):

    date: date
    day: str
    bins: list[str]


class BinScheduleResponse(BaseModel):

    collections: list[BinCollectionResponse]