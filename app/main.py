from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI()

# CORS (optional if frontend and backend are served together)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/hello")
def read_root():
    return {"message": "Hello from FastAPI & React!"}


# Serve React static files
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

# Optional: Serve index.html for all non-API routes (React SPA fallback)
@app.get("/{full_path:path}")
def spa_fallback(full_path: str):
    index_path = os.path.join("frontend", "index.html")
    return FileResponse(index_path)