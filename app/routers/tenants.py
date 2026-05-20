from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.schemas.tenant import TenantCreate, TenantOut
from app.models.tenant import Tenant
from app.core.database import get_db

router = APIRouter(prefix="/tenants", tags=["tenants"])

@router.post("/", response_model=TenantOut)
async def create_tenant(data: TenantCreate, db: AsyncSession = Depends(get_db)):
    new_tenant = Tenant(name=data.name)
    db.add(new_tenant)
    await db.commit()
    await db.refresh(new_tenant)
    return new_tenant

@router.get("/{tenant_id}", response_model=TenantOut)
async def get_tenant(tenant_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Tenant).where(Tenant.id == tenant_id))
    tenant = result.scalar_one_or_none()
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    return tenant

