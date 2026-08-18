import logging

from downloader import download_youtube_audio
from transcriber import transcribe_audio
from summarizer import summarize_text
from chunker import chunk_text
from vectordb import store_chunks
from utils import get_video_id


def process_video(url):

    # Get video ID
    video_id = get_video_id(url)

    # Download YouTube audio
    logging.info("Downloading YouTube video...")
    audio_path = download_youtube_audio(url)

    if not audio_path:
      logging.error("Video download failed. Stopping processing.")
      return None, None

    # Transcribe audio
    logging.info("Transcribing audio...")
    transcript_path, transcript = transcribe_audio(audio_path)

    if not transcript:
      logging.error("Transcription failed. Stopping processing.")
      return None, None

    # Generate summary
    logging.info("Generating summary...")
    summary_path, summary = summarize_text(
        transcript,
        transcript_path
    )

    # Split transcript into chunks
    logging.info("Splitting transcript into chunks...")
    chunks = chunk_text(transcript)

    # Store chunks in ChromaDB
    logging.info("Storing chunks in ChromaDB...")
    store_chunks(chunks, video_id)

    logging.info("Video processing completed.")

    return video_id, summary