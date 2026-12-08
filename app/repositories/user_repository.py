from sqlalchemy.orm import Session

from app.models.user_model import User
from app.schemas.user_schema import UserCreate, UserUpdate


class UserRepository:

    def create(self, db: Session, data: UserCreate):
        user = User(**data.model_dump())

        db.add(user)
        db.commit()
        db.refresh(user)

        return user

    def get_all(self, db: Session):
        return db.query(User).all()

    def get_by_id(self, db: Session, user_id: int):
        return db.query(User).filter(
            User.id == user_id
        ).first()

    def update(self, db: Session, user: User, data: UserUpdate):
        updates = data.model_dump(exclude_unset=True)

        for key, value in updates.items():
            setattr(user, key, value)

        db.commit()
        db.refresh(user)

        return user

    def delete(self, db: Session, user: User):
        db.delete(user)
        db.commit()

    def get_by_email(self, db: Session, email: str):
        return db.query(User).filter(
            User.email == email
        ).first()