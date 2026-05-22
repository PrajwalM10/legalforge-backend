from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import analyze, review
import os

app = FastAPI(
    title="LegalForge AI", 
    description="Contract intelligence for Indian SMBs",
    version="1.0.0"
)

# CORS – allow all origins for deployment (restrict later if needed)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(analyze.router, prefix="/api/v1", tags=["contract"])
app.include_router(review.router, prefix="/api/v1", tags=["review"])

@app.get("/")
def root():
    return {
        "message": "LegalForge AI is running",
        "endpoints": {
            "analyze": "/api/v1/analyze",
            "request_review": "/api/v1/request-review"
        },
        "disclaimer": "This tool provides AI-assisted analysis, not legal advice. Consult a qualified lawyer for legal decisions."
    }

# For running locally (optional)
if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)