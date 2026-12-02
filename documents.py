from itertools import count

from fastapi import APIRouter, HTTPException

from schemas import DocumentCreate, DocumentUpdate


router = APIRouter(prefix="/documents", tags=["Documents"])

documents = {
    1: {"id": 1, "filename": "lecture.pdf", "file_size_kb": 2048},
    2: {"id": 2, "filename": "report.docx", "file_size_kb": 512},
}

document_ids = count(start=max(documents, default=0) + 1)


@router.get("")
async def get_documents():
    return list(documents.values())


@router.get("/{document_id}")
async def get_document(document_id: int):
    document = documents.get(document_id)

    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")

    return document


@router.post("", status_code=201)
async def create_document(data: DocumentCreate):
    document_id = next(document_ids)
    document = {"id": document_id, **data.model_dump()}

    documents[document_id] = document
    return document


@router.patch("/{document_id}")
async def update_document(document_id: int, data: DocumentUpdate):
    document = documents.get(document_id)

    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")

    changes = data.model_dump(exclude_unset=True)
    updated_document = {**document, **changes}

    documents[document_id] = updated_document
    return updated_document


@router.delete("/{document_id}")
async def delete_document(document_id: int):
    document = documents.pop(document_id, None)

    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")

    return {
        "message": "Document deleted successfully",
        "deleted_document": document,
    }