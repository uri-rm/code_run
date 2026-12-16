from fastapi import APIRouter, Depends, status
from sqlmodel import Session, select

from db.conn import get_session
from models.matches import MatchData
from models.schemas import MatchResponse
from models.user import User
from routers.deps import get_db_user

router = APIRouter(prefix="/matches", tags=["matches"])


# Las partidas NO se crean desde aquí: las guarda el servidor al terminar el tiempo
# (ver routers/game.py). Así nadie puede enviar un puntaje inventado.
@router.get("/", response_model=list[MatchResponse], status_code=status.HTTP_200_OK)
def read_matches(session: Session = Depends(get_session), user: User = Depends(get_db_user)):
    stmt = select(MatchData).where(MatchData.user_id == user.id).order_by(MatchData.date.desc()).limit(200)
    return session.exec(stmt).all()
