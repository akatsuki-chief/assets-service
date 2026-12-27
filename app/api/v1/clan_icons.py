from fastapi import APIRouter
from fastapi import Header

from app.api.v1.responses import picture_response
from app.usecases.images import ImageType

router = APIRouter()


# Clans without an icon of their own get a 404, and the website shows a crest instead.
@router.get("/public/api/v1/clan-icons/{clan_id:int}.png")
async def get_clan_icon(
    clan_id: int,
    if_none_match: str | None = Header(None),
):
    return await picture_response(
        directory=ImageType.CLAN_ICON.get_s3_folder(),
        file_name=f"{clan_id}.png",
        known_etag=if_none_match,
    )
