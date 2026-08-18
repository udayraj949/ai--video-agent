import logging
from downloader import download_youtube_audio
from transcriber import transcribe_audio
from summarizer  import  summarize_text
from chunker import chunk_text
from vectordb import store_chunks
from retriever import retrieve
from qa import  answer_qestion
from utils import get_video_id
from agent import run_agent
from memory import (add_user_message, add_assistant_message)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

url = input("Enter YouTube URL: ")

try:
    video_id=get_video_id(url)
    
except ValueError as e:
    logging.error(e)
    exit()
    
logging.info("Downloading YouTube video...")
audio_path = download_youtube_audio(url)

logging.info("Transcribing audio...")
transcript_path, transcript = transcribe_audio(audio_path)




logging.info("Generating summary...")
summary_path, summary = summarize_text(
    transcript,
    transcript_path)



print(f"Summary saved to: {summary_path}")

print("\nSummary Preview:")
print("-" * 40)
print(summary)
print("-" * 40)



logging.info("Splitting transcript into chunks...")
chunks = chunk_text(transcript)

logging.info("Storing chunks in ChromaDB...")
store_chunks(chunks,video_id)
logging.info("Video processing completed.")



print("\nYou can now ask questions.")
print("Type 'exit' to quit.\n")

while True:

    question = input("Ask a question: ")
    if question.lower().strip() == "exit":
        logging.info("Thank you for using the AI Video Assistant!")
        break
    
    add_user_message(question)
    
    answer = run_agent(question,video_id)
    
    #The agent now handles retrieval internally
    
    #print("\nRetrieved Chunks")
    #print("=" * 50)
    
    #print("\nRetrieved Chunks")
    #print("=" * 50)

#for i, (doc, metadata) in enumerate(zip(documents, metadatas), start=1):

    #print(f"\nChunk {i}")
    #print(f"Video ID : {metadata['video_id']}")
    #print(f"Chunk No : {metadata['chunk_number']}")
    #print("=" * 50)
    #print(doc)

    
    
    add_assistant_message(answer)
    
    
    
    print("\nAnswer:")
    print(answer)

    print("=" * 50)
