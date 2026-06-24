import chromadb

from sentence_transformers import SentenceTransformer

# Load embedding model once
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# Create local database
client = chromadb.PersistentClient(
    path="chroma_db"
)

collection = client.get_or_create_collection(
    name="insurance_documents"
)


def add_document(
    document_id,
    text
):
    print("add_document called")


    chunk_size = 1000

    chunks = [
        text[i:i + chunk_size]
        for i in range(
            0,
            len(text),
            chunk_size
        )
    ]

    for idx, chunk in enumerate(chunks):

        embedding = embedding_model.encode(
            chunk
        ).tolist()

        collection.add(
            ids=[
                f"{document_id}_{idx}"
            ],
            embeddings=[
                embedding
            ],
            documents=[
                chunk
            ]
        )

def search_documents(
    query
):

    query_embedding = embedding_model.encode(
        query
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    return results["documents"][0]