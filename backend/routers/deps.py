from fastapi import Depends, HTTPException, status
from sqlmodel import Session, select

from db.conn import get_session
from models.user import User
from security.auth import get_current_user


def get_db_user(session: Session = Depends(get_session), current_user: dict = Depends(get_current_user)) -> User:
    user = session.exec(select(User).where(User.email == current_user["email"])).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user
