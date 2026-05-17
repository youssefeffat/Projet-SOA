from fastapi import APIRouter, Depends, status, Query
from typing import List, Optional

from shared.auth import get_current_user
from dependencies import get_gamification_repo
from Repositories.Interfaces.gamificationInterface import GamificationRepositoryInterface

from Schemas.gamificationSchemas import (
    ChallengeResponse,
    ToggleChallengeRequest,
    ToggleChallengeResponse,
    CreateChallengeRequest,
    CreateChallengeResponse
)

from Controllers.gamificationControllers import (
    get_recommendations_controller,
    toggle_challenge_controller,
    create_challenge_controller
)

router = APIRouter(prefix="/api/challenges", tags=["gamification"])


@router.get(
    "/recommendations",
    response_model=List[ChallengeResponse],
    status_code=status.HTTP_200_OK,
    summary="Get recommended challenges",
    description="Returns a list of challenges recommended for the user, including completion status."
)
async def get_recommendations(
    limit: int = Query(10, le=50, description="Maximum number of items to return"),
    offset: int = Query(0, ge=0, description="Number of items to skip"),
    category: Optional[str] = Query(None, description="Filter challenges by category"),
    completed: Optional[bool] = Query(None, description="Filter challenges by completion status"),
    user_id: str = Depends(get_current_user),
    repo: GamificationRepositoryInterface = Depends(get_gamification_repo)
):
    return get_recommendations_controller(
        user_id, 
        repo, 
        limit=limit, 
        offset=offset, 
        category=category, 
        completed=completed
    )


@router.post(
    "/{challenge_id}/toggle",
    response_model=ToggleChallengeResponse,
    status_code=status.HTTP_200_OK,
    summary="Toggle a challenge completion",
    description="Marks a challenge as completed or uncompleted. Awards or removes points and updates tree planting progress."
)
async def toggle_challenge(
    challenge_id: str,
    payload: ToggleChallengeRequest,
    user_id: str = Depends(get_current_user),
    repo: GamificationRepositoryInterface = Depends(get_gamification_repo)
):
    return toggle_challenge_controller(user_id, challenge_id, payload, repo)


@router.post(
    "",
    response_model=CreateChallengeResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a custom challenge",
    description="Creates a new custom challenge. Points must be between 5 and 500."
)
async def create_challenge(
    payload: CreateChallengeRequest,
    user_id: str = Depends(get_current_user), # Just to ensure they are logged in
    repo: GamificationRepositoryInterface = Depends(get_gamification_repo)
):
    return create_challenge_controller(payload, repo)
