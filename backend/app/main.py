from pathlib import Path

from fastapi import FastAPI
from fastapi import UploadFile
from fastapi import File
from fastapi import Depends
from app.underwriting_service import analyze_risk

from sqlalchemy.orm import Session

from app.database import engine
from app.database import get_db

from app.models import Base
from app.models import Document

from app.pdf_service import extract_text

from app.rag_service import (
    add_document,
    search_documents,
    collection
)

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

UPLOAD_DIR = "uploads"

Path(UPLOAD_DIR).mkdir(
    exist_ok=True
)


@app.get("/")
def root():

    return {
        "message": "AI Underwriting Assistant"
    }
@app.get("/underwrite/{document_id}")

def underwrite(
    document_id: int,
    db: Session = Depends(get_db)
):

    document = db.query(
        Document
    ).filter(
        Document.id == document_id
    ).first()

    if not document:

        return {
            "error": "Document not found"
        }

    result = analyze_risk(
        document.content
    )

    return {
        "document_id": document.id,
        "filename": document.filename,
        **result
    }

@app.get("/count")
def count():

    return {
        "count": collection.count()
    }


@app.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    file_path = f"{UPLOAD_DIR}/{file.filename}"

    # Save uploaded file
    with open(file_path, "wb") as buffer:

        buffer.write(
            await file.read()
        )

    # Extract text
    extracted_text = extract_text(
        file_path
    )

    # Store in PostgreSQL
    document = Document(
        filename=file.filename,
        content=extracted_text
    )

    db.add(document)

    db.commit()

    db.refresh(document)

    print(
        f"Document ID: {document.id}"
    )

    print(
        f"Text Length: {len(extracted_text)}"
    )

    # Store embeddings in ChromaDB
    add_document(
        document.id,
        extracted_text
    )

    return {
        "id": document.id,
        "filename": document.filename,
        "text_length": len(extracted_text)
    }


@app.get("/search")
def search(
    query: str
):

    documents = search_documents(
        query
    )

    return {
        "query": query,
        "results": documents
    }


@app.get("/documents")
def get_documents(
    db: Session = Depends(get_db)
):

    documents = db.query(
        Document
    ).all()

    return [
        {
            "id": doc.id,
            "filename": doc.filename
        }
        for doc in documents
    ]
