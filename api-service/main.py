from fastapi import FastAPI
from database import Base, engine, SessionLocal
from models import Image
import redis

app = FastAPI()
Base.metadata.create_all(bind=engine)

r = redis.Redis(host="redis", port=6379, decode_responses=True)

@app.post("/import/google-drive")
def import_images(data: dict):
    r.lpush("jobs", data["folder_url"])
    return {"status": "Import started"}

@app.get("/images")
def get_images():
    db = SessionLocal()
    return db.query(Image).all()
