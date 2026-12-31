"""
NeuroVet AI - Production API
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Dict, List, Optional
import logging
import os

from neurovet.xray.analyzer import XRayAnalyzer

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="NeuroVet AI",
    description="AI-Powered Veterinary Diagnosis System",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize analyzer
analyzer = XRayAnalyzer()

# Pydantic models
class DiagnosisResult(BaseModel):
    diagnosis: str
    confidence: float
    recommendations: List[str]
    model_type: str

class HealthCheck(BaseModel):
    status: str
    version: str
    model_loaded: bool

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "message": "NeuroVet AI API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "xray": "/api/v1/analyze/xray",
            "health": "/health"
        }
    }

@app.get("/health", response_model=HealthCheck, tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return HealthCheck(
        status="healthy",
        version="1.0.0",
        model_loaded=analyzer.model is not None
    )

@app.post("/api/v1/analyze/xray", response_model=DiagnosisResult, tags=["Analysis"])
async def analyze_xray(file: UploadFile = File(...)):
    """
    Analyze X-ray image

    Upload an X-ray image for AI-powered diagnosis
    """
    try:
        # Validate file type
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")

        # Read image bytes
        image_bytes = await file.read()

        # Check file size (max 10MB)
        if len(image_bytes) > 10 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="File too large (max 10MB)")

        # Analyze
        result = analyzer.predict(image_bytes)

        return DiagnosisResult(**result)

    except Exception as e:
        logger.error(f"Analysis error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/classes", tags=["Info"])
async def get_classes():
    """Get list of detectable conditions"""
    return {
        "classes": analyzer.class_names,
        "count": len(analyzer.class_names)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
