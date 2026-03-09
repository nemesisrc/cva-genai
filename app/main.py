from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from app.api.chat import router as chat_router
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(title="CVA Bot Demo")

# CORS middleware to allow the frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the chat router
app.include_router(chat_router)

# Serve the frontend at the root
@app.get("/")
async def read_index():
    return FileResponse("frontend/index.html")

# Optional: Serve other static files if needed
# app.mount("/static", StaticFiles(directory="frontend"), name="static")