from fastapi import APIRouter, Query

from app.schemas.bins import BinScheduleResponse
from app.services.bin_service import BinService


router = APIRouter(
    prefix="/bins",
    tags=["Bins"],
)


service = BinService()


@router.get(
    "",
    response_model=BinScheduleResponse,
)
def get_bin_schedule(
    count: int = Query(
        default=2,
        ge=1,
        le=10,
    )
):
    return {
        "collections":
            service.get_next_collections(
                count=count
            )
    }