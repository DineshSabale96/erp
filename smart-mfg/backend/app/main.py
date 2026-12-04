from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from .api.routes import router
from .seed.seed import run as seed

@asynccontextmanager
async def lifespan(app):
    seed()
    yield

app = FastAPI(title="Smart Manufacturing ERP + MES", lifespan=lifespan)
app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(Path(__file__).parent / "static" / "index.html")
