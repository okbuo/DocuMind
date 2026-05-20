from fastapi import Depends, Header, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from app.core.database import get_db
from app.core.security import get_current_user

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_tenant(tenant_id: str = Header(...)):
    if not tenant_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="X-Tenant-ID header missing")
    return tenant_id

def get_db_with_tenant(db=Depends(get_db), tenant_id=Depends(get_tenant)):
    return db, tenant_id

async def get_current_active_user(username: str = Depends(get_current_user)):
    return username

