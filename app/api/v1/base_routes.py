from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user import UserCreate, UserUpdate
from app.services.user_service import UserService

router = APIRouter()


@router.post("/users")
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    result = UserService.create_user(db, user)

    return {
        "message": "User created successfully",
        "data": result
    }


@router.get("/users")
def get_users(db: Session = Depends(get_db)):

    users = UserService.get_all_users(db)

    return {
        "message": "Users fetched successfully",
        "data": users
    }


@router.get("/users/{user_id}")
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = UserService.get_user_by_id(db, user_id)

    return {
        "message": "User fetched successfully",
        "data": user
    }


@router.put("/users/{user_id}")
def update_user(
    user_id: int,
    user: UserUpdate,
    db: Session = Depends(get_db)
):

    updated_user = UserService.update_user(
        db,
        user_id,
        user
    )

    return {
        "message": "User updated successfully",
        "data": updated_user
    }


@router.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    UserService.delete_user(db, user_id)

    return {
        "message": "User deleted successfully"
    }