from qdrant_client import QdrantClient

from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct
)

from sentence_transformers import SentenceTransformer

import atexit


# =========================
# QDRANT CLIENT
# =========================

client = QdrantClient(
    path="./qdrant_data"
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# =========================
# CLEAN SHUTDOWN
# =========================

atexit.register(client.close)


# =========================
# CREATE COLLECTION
# =========================

def create_collection():

    try:

        client.recreate_collection(
            collection_name="syllabus",
            vectors_config=VectorParams(
                size=384,
                distance=Distance.COSINE
            )
        )

        print("Qdrant collection created")

    except Exception as e:

        print("Collection creation error:", e)


# =========================
# INSERT CHUNKS
# =========================

def add_chunk(
    idx: int,
    text: str
):

    vector = model.encode(
        text
    ).tolist()

    client.upsert(
        collection_name="syllabus",
        points=[
            PointStruct(
                id=idx,
                vector=vector,
                payload={
                    "text": text
                }
            )
        ]
    )


# =========================
# RETRIEVE CHUNKS
# =========================

def retrieve(
    query: str,
    limit: int = 5
):

    vector = model.encode(
        query
    ).tolist()

    try:

        results = client.query_points(
            collection_name="syllabus",
            query=vector,
            limit=limit
        )

        return [
            point.payload["text"]
            for point in results.points
        ]

    except Exception as e:

        print("Search error:", e)

        return []


# =========================
# TEST
# =========================

if __name__ == "__main__":

    create_collection()

    add_chunk(
        1,
        "Backpropagation computes gradients using chain rule."
    )

    add_chunk(
        2,
        "Gradient descent updates neural network weights."
    )

    print(
        retrieve(
            "Explain backpropagation"
        )
    )