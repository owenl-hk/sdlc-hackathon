"""FastAPI entrypoint. CVs are processed in memory only and never written to disk."""
import json
import os

from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, File, Form, UploadFile  # noqa: E402
from fastapi.middleware.cors import CORSMiddleware  # noqa: E402
from fastapi.responses import StreamingResponse  # noqa: E402

from .cv_parser import SAMPLE_CV, CVValidationError, extract_text, validate  # noqa: E402
from .pipeline import llm_model, run_pipeline  # noqa: E402
from .schemas import Preferences  # noqa: E402

app = FastAPI(title="PathForge API")
app.add_middleware(CORSMiddleware, allow_origins=os.getenv("CORS_ORIGINS", "*").split(","), allow_methods=["*"], allow_headers=["*"])


@app.get("/api/health")
def health():
    return {"ok": True, "llm": llm_model() or "offline",
            "serpapi": bool(os.getenv("SERPAPI_API_KEY")), "adzuna": bool(os.getenv("ADZUNA_APP_ID")), "tavily": bool(os.getenv("TAVILY_API_KEY"))}


def sse(obj: dict) -> str:
    return f"data: {json.dumps(obj)}\n\n"


@app.post("/api/roadmap")
async def roadmap(preferences: str = Form(...), use_sample: bool = Form(False), cv: UploadFile | None = File(None)):
    prefs = Preferences.model_validate_json(preferences)
    try:
        if use_sample or cv is None:
            text = SAMPLE_CV
        else:
            text = extract_text(cv.filename or "", await cv.read())
        validate(text)
    except CVValidationError as e:
        msg = str(e)

        async def err():
            yield sse({"type": "validation_error", "message": msg})
        return StreamingResponse(err(), media_type="text/event-stream")

    async def stream():
        try:
            async for event in run_pipeline(text, prefs):
                yield sse(event)
        except Exception as e:  # noqa: BLE001
            yield sse({"type": "error", "message": f"Pipeline failed: {e}"})

    return StreamingResponse(stream(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})
