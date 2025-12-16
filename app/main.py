from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.separator import separate_audio

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://audiolab.artglassesquadrias.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SeparateRequest(BaseModel):
    file_path: str

@app.post("/separate")
def separate(req: SeparateRequest):
    try:
        result = separate_audio(req.file_path)
        return {
            "ok": True,
            "stems": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
