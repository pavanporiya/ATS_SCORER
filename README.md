# 📄 ATS Scorer — AI Resume Analyzer

An AI-powered Resume Analyzer that scores resumes against Applicant Tracking Systems (ATS) and provides actionable improvement suggestions.

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.13 |
| Backend | FastAPI |
| Frontend | Streamlit |
| Database | PostgreSQL / SQLite |
| ORM | SQLAlchemy 2.0 |
| Migrations | Alembic |
| Validation | Pydantic v2 |

## Project Structure

```
AtsScorer/
├── app/                      # FastAPI backend
│   ├── api/                  # API routes & dependencies
│   │   ├── deps.py           # Shared dependencies (DB session, auth)
│   │   └── v1/               # Versioned API
│   │       ├── router.py     # Aggregated v1 router
│   │       └── endpoints/    # Individual endpoint modules
│   ├── core/                 # Configuration, logging, exceptions
│   ├── db/                   # Database engine & session
│   ├── models/               # SQLAlchemy ORM models
│   ├── schemas/              # Pydantic request/response models
│   ├── services/             # Business logic layer
│   ├── repositories/         # Data access layer
│   └── main.py               # FastAPI application factory
├── frontend/                 # Streamlit frontend
│   ├── app.py                # Entry point
│   └── pages/                # Multi-page app
├── alembic/                  # Database migrations
├── tests/                    # Test suite
├── .env.example              # Environment variable template
├── alembic.ini               # Alembic configuration
├── requirements.txt          # Production dependencies
├── requirements-dev.txt      # Dev/test dependencies
├── run.py                    # Server entry point
└── README.md
```

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/pavanporiya/ATS_SCORER.git
cd ATS_SCORER
```

### 2. Create a Virtual Environment

```bash
python3.13 -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
# For development:
pip install -r requirements-dev.txt
```

### 4. Configure Environment

```bash
cp .env.example .env
# Edit .env with your settings (database URL, etc.)
```

### 5. Run Database Migrations

```bash
alembic upgrade head
```

### 6. Start the Backend

```bash
python run.py
# or
uvicorn app.main:app --reload
```

The API will be available at: **http://localhost:8000**
- Swagger Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 7. Start the Frontend

```bash
streamlit run frontend/app.py
```

The frontend will be available at: **http://localhost:8501**

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/health` | Health check with DB status |

## Running Tests

```bash
pytest
# With coverage:
pytest --cov=app
```

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `APP_NAME` | ATS Scorer | Application name |
| `APP_VERSION` | 0.1.0 | Application version |
| `DEBUG` | false | Enable debug mode |
| `DATABASE_URL` | sqlite:///ats_scorer.db | Database connection string |
| `LOG_LEVEL` | INFO | Logging level |
| `CORS_ORIGINS` | ["http://localhost:8501"] | Allowed CORS origins |
| `HOST` | 0.0.0.0 | Server host |
| `PORT` | 8000 | Server port |

## Architecture

The project follows **Clean Architecture** principles:

```
API Layer → Services Layer → Repositories Layer → Database
     ↑            ↑                ↑
  Schemas    Business Logic    Data Access
```

- **API Layer**: HTTP request handling, input validation, response formatting
- **Services Layer**: Business logic orchestration
- **Repositories Layer**: Database query abstraction
- **Core**: Configuration, logging, and error handling (shared)

## License

MIT
