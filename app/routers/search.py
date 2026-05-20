from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.document import Document
from app.core.dependencies import get_db_with_tenant

router = APIRouter(prefix="/search", tags=["search"])

@router.get("/")
async def semantic_search(q: str, db_tenant = Depends(get_db_with_tenant)):
    db, tenant_id = db_tenant
    result = await db.execute(
        select(Document).where(Document.tenant_id == tenant_id, Document.extracted_text.ilike(f"%{q}%"))
    )
    docs = result.scalars().all()
    return {"count": len(docs), "results": docs}

