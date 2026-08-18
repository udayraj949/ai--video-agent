from config import COLLECTION_NAME,EMBED_MODEL,DATABASE_PATH
import logging
import chromadb
import ollama

client = chromadb.PersistentClient(path=DATABASE_PATH)

collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)


def store_chunks(chunks, video_id):

    existing_video = collection.get(
        where={
            "video_id": video_id
        }
    )

    if len(existing_video["ids"]) > 0:
        logging.info("Video already processed.")
        return

    ids = []
    documents=[]
    embeddings = []
    metadatas = []

    for i, chunk in enumerate(chunks):

        try:
            response = ollama.embed(
                model=EMBED_MODEL,
                input=chunk
            )

        except Exception as e:
            logging.error(f"Failed to generate embedding for chunk{i+1}: {e}")
            continue

        embedding = response["embeddings"][0]

        ids.append(f"{video_id}_{i + 1}")
        documents.append(chunk)
        embeddings.append(embedding)

        metadatas.append(
            {
                "video_id": video_id,
                "chunk_number": i + 1
            }
        )
    if not ids:
     logging.error("No embeddings were generated. Nothing to store.")
     return
    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    logging.info(f"{len(chunks)} chunks stored successfully!")