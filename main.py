from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import subprocess
import uuid
import os

app = FastAPI()

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

class DownloadRequest(BaseModel):
    url: str

@app.post("/download")
def download_video(req: DownloadRequest):
    filename = f"{uuid.uuid4()}.mp4"
    output_path = os.path.join(DOWNLOAD_DIR, filename)

    command = [
        "yt-dlp",
        "-t", "mp4",
        "-o", output_path,
        req.url
    ]

    try:
        subprocess.run(
            command,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
    except subprocess.CalledProcessError as e:
        raise HTTPException(
            status_code=500,
            detail=e.stderr.decode()
        )

    return {
        "status": "success",
        "file": filename
    }

# Render-compatible entrypoint
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",          # this must match 'app' variable name
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000))
    )
