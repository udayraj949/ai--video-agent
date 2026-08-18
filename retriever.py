from config import COLLECTION_NAME,TOP_K,EMBED_MODEL,DATABASE_PATH
import logging
import chromadb
import ollama

client=chromadb.PersistentClient(path=DATABASE_PATH)

collection=client.get_or_create_collection(
    name=COLLECTION_NAME
    
)

def retrieve(question,video_id):
    logging.info("Generating embedding for user question...")
    try:
       response=ollama.embed(
        model=EMBED_MODEL,
        input=question
    )
    except Exception as e:
      logging.error(f"Failed to generate question embedding: {e}")
      return [], []
    
    question_embedding = response["embeddings"][0]
    
    logging.info("Searching ChromaDB...")
    
    results = collection.query(
     query_embeddings=[question_embedding],
     n_results=TOP_K,
     where={"video_id":video_id},
     include=["documents", "metadatas", "distances"]

   )
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]
    
    #logging.info(f"Retrieved documents: {documents}")
    #logging.info(f"Retrieved metadata: {metadatas}")
    #logging.info(f"Retrieved distances: {distances}")
    logging.info(f"Retrieved {len(documents)} chunks.")


    return documents,metadatas