from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

app = FastAPI()


class DocumentCreate(BaseModel):
    filename: str = Field(min_length=1)
    file_size_kb: int = Field(gt=0)

    @field_validator("filename")
    @classmethod
    def validate_filename(cls, filename: str) -> str:
        name, dot, extension = filename.rpartition(".")

        if not dot or not name.strip() or extension.lower() not in {"pdf", "docx"}:
            raise ValueError("The file must have a name before the .pdf or .docx extension.")

        return filename


@app.get("/")
def home():
    return {"message": "Welcome to DocMind AI!"}


@app.get("/documents")
def get_documents():
    return list(documents.values())


@app.get("/documents/{document_id}")
def get_document(document_id: int):

    document = documents.get(document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return document

@app.post("/documents", status_code=201)
def create_document(data: DocumentCreate):
    document_id = max(documents, default=0) + 1

    document = {
        "id": document_id,
        "filename": data.filename,
        "file_size_kb": data.file_size_kb,
    }

    documents[document_id] = document
    return document