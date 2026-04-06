from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.guidance import router as guidance_router

app = FastAPI(title="Dermis AI Production Server")

# Production Grade Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with your React URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registering the separate routes file
app.include_router(guidance_router, prefix="/api/v1/guidance", tags=["Guidance"])

@app.get("/")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"} # [cite: 4]