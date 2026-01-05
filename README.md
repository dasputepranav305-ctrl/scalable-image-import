# Scalable Image Import System

## Live URL
*(Will be updated after deployment)*

## Architecture
- API Service (FastAPI)
- Worker Service (Async background jobs)
- Redis Queue
- PostgreSQL Database
- Frontend UI

## APIs
- POST /import/google-drive
- GET /images

## Scalability
- Queue-based processing
- Independent worker scaling
- Fault-tolerant design
- Handles large imports (10,000+ images)

## Setup
```bash
docker-compose up --build
