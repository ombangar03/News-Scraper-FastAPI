from fastapi import FastAPI
from News_routes import router

app = FastAPI(
    title="RTTNews Scraper API",
    description="Scrapes RTTNews categories and returns structured JSON",
    version="1.0.0"
)

app.include_router(router)


# ── Run with: uvicorn main:app --reload ──