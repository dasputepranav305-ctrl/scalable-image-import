import redis, time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Image

r = redis.Redis(host="redis", port=6379, decode_responses=True)

engine = create_engine("postgresql://user:pass@postgres:5432/images")
Session = sessionmaker(bind=engine)

while True:
    job = r.brpop("jobs", timeout=5)
    if not job:
        continue

    db = Session()
    image = Image(
        name="sample.jpg",
        google_drive_id="drive123",
        size=12345,
        mime_type="image/jpeg",
        storage_path="s3://bucket/sample.jpg"
    )
    db.add(image)
    db.commit()
