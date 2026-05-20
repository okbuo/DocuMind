import os
from celery import Celery
from app.services.ocr import perform_ocr
from app.services.llm import summarize_text

celery = Celery(
    "documind_worker",
    broker=os.getenv("CELERY_BROKER_URL", "amqp://rabbitmq:5672/"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "rpc://")
)

@celery.task(name="process_document")
def process_document(document_id: int, tenant_id: int):
    file_path = f"storage/{document_id}.pdf"
    if not os.path.exists(file_path):
        return
    text = perform_ocr(file_path)
    summary = summarize_text(text)
    from app.core.database import engine
    from sqlalchemy.ext.asyncio import AsyncSession
    from sqlalchemy.future import select
    from app.models.document import Document
    async def update():
        async with AsyncSession(engine) as session:
            result = await session.execute(select(Document).where(Document.id == document_id))
            doc = result.scalar_one_or_none()
            if doc:
                doc.extracted_text = text
                doc.summary = summary
                doc.status = "DONE"
                await session.commit()
    import asyncio
    asyncio.run(update())

