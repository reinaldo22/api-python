from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.schemas.user_schema import UserCreate, UserUpdate

from app.repositories.user_repository import UserRepository


class UserService:

    def __init__(self):
        self.repository = UserRepository()

    def get_all(self, db: Session):

        return self.repository.get_all(db)

    def get_by_id(self, db: Session, user_id: int):

        user = self.repository.get_by_id(db, user_id)

        if not user:
            raise HTTPException(
                status_code=404,
                detail="Usuário não encontrado"
            )

        return user

    def create(self, db: Session, data: UserCreate):

        existing = self.repository.get_by_email(
            db,
            data.email
        )

        if existing:
            raise HTTPException(
                status_code=409,
                detail="E-mail já cadastrado"
            )

        return self.repository.create(db, data)

    def update(self, db: Session, user_id: int, data: UserUpdate):

        user = self.get_by_id(db, user_id)

        if data.email is not None and data.email != user.email:

            existing = self.repository.get_by_email(
                db,
                data.email
            )

            if existing:
                raise HTTPException(
                    status_code=409,
                    detail="E-mail já cadastrado"
                )

        return self.repository.update(db, user, data)

    def delete(self, db: Session, user_id: int):

        user = self.get_by_id(db, user_id)

        self.repository.delete(db, user)
