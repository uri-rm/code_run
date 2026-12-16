from fastapi import APIRouter, Depends, status
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from db.conn import get_session
from models.schemas import GoogleAuthRequest
from models.user import User
from security.auth import create_access_token, get_current_user, oauth2_scheme, revoke_token
from security.authgoogle import verify_google_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/google", response_model=dict, status_code=status.HTTP_200_OK)
async def google_auth(body: GoogleAuthRequest, session: Session = Depends(get_session)):
    user_info = await verify_google_token(body.code, body.redirect_uri)
    email = user_info["email"]
    name = user_info.get("name") or email.split("@")[0]

    user = session.exec(select(User).where(User.email == email)).first()
    if user is None:
        user = User(username=name, email=email)
        session.add(user)
        try:
            session.commit()
        except IntegrityError:  # dos logins simultáneos del mismo usuario nuevo
            session.rollback()

    token = create_access_token(email=email, name=name, picture=user_info.get("picture"))
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {"email": email, "name": name, "picture": user_info.get("picture")},
    }


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(token: str = Depends(oauth2_scheme), _user: dict = Depends(get_current_user)):
    """Revoca el token actual."""
    revoke_token(token)
