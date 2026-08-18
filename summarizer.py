from config import SUMMARY_DIR,CHAT_MODEL
import logging
import ollama
import os



os.makedirs(SUMMARY_DIR, exist_ok=True)


def summarize_text(transcript, transcript_path):

    prompt = f"""
You are an AI assistant.

Summarize the following transcript into concise bullet points.

Transcript:

{transcript}
"""
    try:
      response = ollama.chat(
        model=CHAT_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    except Exception as e:
        logging.error(f"Summary generation failed: {e}")
        return None, None

    summary = response["message"]["content"]

    filename = os.path.basename(transcript_path)
    filename = os.path.splitext(filename)[0]

    summary_path = os.path.join(
        SUMMARY_DIR,
        filename + "_summary.txt"
    )

    with open(summary_path, "w", encoding="utf-8") as file:
        file.write(summary)
        
    logging.info("Summary generated successfully.")
    logging.info(f"Summary saved to: {summary_path}")

    return summary_path, summary