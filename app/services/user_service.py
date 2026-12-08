from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.models.user_model import User
from app.schemas.user_schema import UserCreate, UserUpdate

from app.repositories.user_repository import UserRepository


class UserService:

    def __init__(self):
        self.repository = UserRepository()

    def find_all(self, db: Session):

        return self.repository.find_all(db)

    def find_by_id(self, db: Session, user_id: int):

        user = self.repository.find_by_id(db, user_id)

        if not user:
            raise HTTPException(
                status_code=404,
                detail="Usuário não encontrado"
            )

        return user

    def create(self, db: Session, data: UserCreate):

        existing = self.repository.find_by_email(
            db,
            data.email
        )

        if existing:
            raise HTTPException(
                status_code=409,
                detail="E-mail já cadastrado"
            )

        user = User(
            name=data.name,
            email=data.email
        )

        return self.repository.save(db, user)

    def update(self, db: Session, user_id: int, data: UserUpdate):

        user = self.find_by_id(db, user_id)

        if data.email is not None and data.email != user.email:

            existing = self.repository.find_by_email(
                db,
                data.email
            )

            if existing:
                raise HTTPException(
                    status_code=409,
                    detail="E-mail já cadastrado"
                )

            user.email = data.email

        if data.name is not None:
            user.name = data.name

        return self.repository.update(db, user)

    def delete(self, db: Session, user_id: int):

        user = self.find_by_id(db, user_id)

        self.repository.delete(db, user)