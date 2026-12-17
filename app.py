
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi import Request
from pydantic import BaseModel, Field
import logging
from pathlib import Path

from fastapi import HTTPException
from fastapi.responses import FileResponse



logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

from model import generate_presentation

app = FastAPI(title="AI PowerPoint Generator")

app.mount("/static", StaticFiles(directory="static"), name="static")


class PPTRequest(BaseModel):
    topic: str = Field(min_length=3, max_length=200)
    slide_count: int = Field(default=5, ge=3, le=15)


@app.get("/", response_class=HTMLResponse)
def home():
    return Path("templates/index.html").read_text(encoding="utf-8")


@app.post("/generate")
def generate(request: PPTRequest):
    try:
        topic = request.topic.strip()

        if not topic:
            raise HTTPException(
                status_code=400,
                detail="Please enter a presentation topic."
            )

        path = generate_presentation(
            topic,
            request.slide_count
        )

        return FileResponse(
            path=str(path),
            media_type=(
                "application/vnd.openxmlformats-officedocument."
                "presentationml.presentation"
            ),
            filename=path.name,
        )

    except HTTPException:
        raise

    except Exception as e:
        logger.exception("PowerPoint generation failed")

        # Local debugging only. Do not expose exception details
        # to users in a deployed production application.
        raise HTTPException(
            status_code=500,
            detail=f"Generation failed: {type(e).__name__}: {e}"
        )
