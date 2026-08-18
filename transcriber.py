from config import TRANSCRIPT_DIR
import os
import logging
import whisper

logging.info("Loading Whisper model...")
model = whisper.load_model("base")
logging.info("Whisper model loaded successfully!")


def transcribe_audio(audio_path):

    try:
        result = model.transcribe(audio_path)

    except Exception as e:
        logging.error(f"Transcription failed: {e}")
        return None, None




    transcript = result["text"]

    os.makedirs(TRANSCRIPT_DIR, exist_ok=True)

    transcript_path = os.path.join(
        TRANSCRIPT_DIR,
        os.path.splitext(os.path.basename(audio_path))[0] + ".txt"
    )

    with open(transcript_path, "w", encoding="utf-8") as file:
        file.write(transcript)

    logging.info("Transcription completed.")
    logging.info(f"Transcript saved to: {transcript_path}")

    return transcript_path, transcript