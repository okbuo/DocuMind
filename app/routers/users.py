from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.dependencies import get_current_active_user, get_db_with_tenant
from app.schemas.user import UserOut
from app.models.user import User

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me", response_model=UserOut)
async def read_current_user(credentials: str = Depends(get_current_active_user), db_tenant = Depends(get_db_with_tenant)):
    db, tenant_id = db_tenant
    result = await db.execute(select(User).where(User.email == credentials, User.tenant_id == tenant_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

