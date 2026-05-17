import sys
import os
src_path = os.path.dirname(os.path.abspath(__file__))
if src_path not in sys.path:
    sys.path.insert(0, src_path)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from database.database import test_supabase_connection

load_dotenv()

try:
    from config import ALLOWED_ORIGINS as CONFIG_ALLOWED_ORIGINS, PORT as CONFIG_PORT
except Exception:
    CONFIG_ALLOWED_ORIGINS = None
    CONFIG_PORT = None

app = FastAPI(title="Viveris Carbone - Community Service")

if CONFIG_ALLOWED_ORIGINS is not None:
    origins = CONFIG_ALLOWED_ORIGINS
else:
    origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from Routes.communityRoutes import router as community_router
from Routes.friendsRoutes import router as friends_router
app.include_router(community_router)
app.include_router(friends_router)

@app.on_event("startup")
async def startup_event():
    print("🚀 Starting Community Service...")
    test_supabase_connection()

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "service": "community"}

if __name__ == "__main__":
    import uvicorn
    port = int(CONFIG_PORT or os.getenv("PORT", 8005))
    uvicorn.run("src.main:app", host="0.0.0.0", port=port, reload=True)
