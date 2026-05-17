from fastapi import APIRouter, Depends, status, Query
from typing import List

from shared.auth import get_current_user
from dependencies import get_community_repo
from Repositories.Interfaces.communityInterface import CommunityRepositoryInterface

from Schemas.communitySchemas import LeaderboardEntry
from Controllers.communityControllers import get_leaderboard_controller

router = APIRouter(prefix="/api/community", tags=["community"])

@router.get(
    "/leaderboard",
    response_model=List[LeaderboardEntry],
    status_code=status.HTTP_200_OK,
    summary="Get Community Leaderboard",
    description="Returns the list of top users sorted by points, including their rank and calculated percentage for the podium."
)
async def get_leaderboard(
    limit: int = Query(10, le=50, description="Maximum number of items to return"),
    offset: int = Query(0, ge=0, description="Number of items to skip"),
    user_id: str = Depends(get_current_user), # Optional or required based on business rule
    repo: CommunityRepositoryInterface = Depends(get_community_repo)
):
    return get_leaderboard_controller(repo, limit=limit, offset=offset)
