from config import DOWNLOAD_DIR
import logging
import yt_dlp
import os


os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def download_youtube_audio(url):
    logging.info("Downloading YouTube audio...")
    output_path = os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s")

    ydl_opts = {
        "format": "bv*+ba/b",
        "outtmpl": output_path,
            "quiet": True,
            "no_warnings": True,
        
        "js_runtimes": {
           "deno": {
               "path": r"C:\Users\udayr\.deno\bin\deno.exe"
    }
},
        
        
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav",
            }
        ],
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
         info = ydl.extract_info(url, download=True)
    except Exception as e:
        logging.error(f"Download failed: {e}")
        return None
    filename = os.path.splitext(
            ydl.prepare_filename(info)
        )[0] + ".wav"
    logging.info("Download completed successfully.")

    return filename
      