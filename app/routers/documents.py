from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.schemas.document import DocumentOut
from app.models.document import Document
from app.core.dependencies import get_db_with_tenant, get_current_active_user
import os

router = APIRouter(prefix="/documents", tags=["documents"])

@router.post("/upload", response_model=DocumentOut)
async def upload_document(file: UploadFile = File(...), db_tenant = Depends(get_db_with_tenant), current_user: str = Depends(get_current_active_user)):
    db, tenant_id = db_tenant
    contents = await file.read()
    os.makedirs("storage", exist_ok=True)
    path = f"storage/{file.filename}"
    with open(path, "wb") as f:
        f.write(contents)
    new_doc = Document(filename=file.filename, tenant_id=tenant_id, status="PENDING")
    db.add(new_doc)
    await db.commit()
    await db.refresh(new_doc)
    from app.services.tasks import process_document
    process_document.delay(new_doc.id, tenant_id)
    return new_doc

@router.get("/{doc_id}/status", response_model=DocumentOut)
async def get_status(doc_id: int, db_tenant = Depends(get_db_with_tenant)):
    db, tenant_id = db_tenant
    result = await db.execute(select(Document).where(Document.id == doc_id, Document.tenant_id == tenant_id))
    doc = result.scalar_one_or_none()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc

