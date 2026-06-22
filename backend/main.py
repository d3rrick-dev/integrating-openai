from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from backend.schemas import GenerationRequest, GenerationResponse
from backend.services import OpenAIService

app = FastAPI(title="AI Text Processor API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

openai_service = OpenAIService()

@app.post("/api/generate", response_model=GenerationResponse)
async def generate_text(payload: GenerationRequest):
    try:
        ai_result = await openai_service.generate_response(payload.text)
        return GenerationResponse(success=True, data=ai_result, error=None)
    
    except ValueError as val_err:
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"success": False, "data": "", "error": str(val_err)}
        )
    except Exception as exc:
        return JSONResponse(
            status_code=status.HTTP_502_BAD_GATEWAY,
            content={"success": False, "data": "", "error": str(exc)}
        )

app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")