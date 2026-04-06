from fastapi import APIRouter
from ...models.user import UserResponse, UserCreate, UserUpdate

router = APIRouter(prefix="/user", tags=["user"])

@router.get("/", response_model=list[UserResponse], status_code=200)
async def get_users():
    return {"users": "all"}

@router.get("/{user_id}", response_model=UserResponse, status_code=200)
async def get_user(user_id: int):
    return {"user": user_id}


@router.post("/", response_model= UserResponse, status_code=201)
async def create_user(user: UserCreate):
    return {"user": "created"}


@router.put("/{user_id}", response_model=UserResponse, status_code=200)
async def update_user(user_id: int, user: UserUpdate):
    return {"user": user_id}


@router.delete("/{user_id}",status_code=204)
async def delete_user(user_id: int):
    return {"user": user_id}