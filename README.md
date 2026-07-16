# 📄 ATS Scorer — AI Resume Analyzer

An AI-powered Resume Analyzer that scores resumes for ATS (Applicant Tracking System) compatibility and provides actionable improvement suggestions.

## Workflow

```
User opens website
       ↓
Uploads Resume (PDF/DOCX)
       ↓
(Optional) Uploads Job Description
       ↓
Resume gets parsed
       ↓
ATS Engine analyzes resume
       ↓
Job Matching Engine compares resume with JD
       ↓
AI generates improvement suggestions
       ↓
Dashboard displays analytics
       ↓
User downloads PDF report
```

> **Note:** This is a stateless analyzer — no authentication, no user accounts, no persistent storage.

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.13 |
| Backend | FastAPI |
| Frontend | Streamlit |
| Validation | Pydantic v2 |
| PDF Parsing | PyPDF2 |
| DOCX Parsing | python-docx |
| Report Generation | ReportLab |

## Project Structure

```
AtsScorer/
├── app/                         # FastAPI backend
│   ├── api/                     # API routes & dependencies
│   │   ├── deps.py              # Shared dependencies (file validation)
│   │   └── v1/                  # Versioned API
│   │       ├── router.py        # Aggregated v1 router
│   │       └── endpoints/       # Individual endpoint modules
│   │           ├── health.py    # Health check
│   │           ├── analyze.py   # Resume analysis endpoints
│   │           └── report.py    # Report download endpoints
│   ├── core/                    # Configuration, logging, exceptions
│   │   ├── config.py            # Pydantic Settings
│   │   ├── logging.py           # Centralized logging (console + file)
│   │   ├── exceptions.py        # Exception hierarchy & handlers
│   │   └── security.py          # Future security utilities
│   ├── parsers/                 # Resume file parsing
│   │   ├── pdf_parser.py        # PDF text extraction
│   │   ├── docx_parser.py       # DOCX text extraction
│   │   └── extractor.py         # Parser orchestrator
│   ├── ats_engine/              # ATS scoring engine
│   │   ├── scorer.py            # Main scoring orchestrator
│   │   ├── weights.py           # Scoring category weights
│   │   ├── keyword_matcher.py   # Keyword analysis
│   │   ├── grammar_checker.py   # Grammar quality checking
│   │   ├── section_detector.py  # Resume section detection
│   │   ├── skill_matcher.py     # Skills evaluation
│   │   ├── experience_matcher.py # Experience analysis
│   │   ├── education_matcher.py # Education analysis
│   │   └── formatting_checker.py # Formatting quality check
│   ├── ai/                      # AI/LLM integration
│   │   ├── llm.py               # LLM client abstract base
│   │   ├── prompt_builder.py    # Prompt construction
│   │   ├── resume_improver.py   # Improvement suggestions
│   │   └── career_advisor.py    # Career guidance
│   ├── reports/                 # Report generation
│   │   ├── pdf_generator.py     # PDF rendering
│   │   ├── charts.py            # Score visualization charts
│   │   └── report_builder.py    # Report orchestrator
│   ├── schemas/                 # Pydantic request/response models
│   │   ├── common.py            # Base response, error models
│   │   ├── health.py            # Health check schemas
│   │   ├── resume.py            # Resume data schemas
│   │   ├── analysis.py          # Analysis result schemas
│   │   └── report.py            # Report schemas
│   ├── services/                # Business logic orchestration
│   │   ├── resume_service.py    # Resume parsing orchestration
│   │   ├── analysis_service.py  # Full analysis pipeline
│   │   └── report_service.py    # Report generation orchestration
│   ├── utils/                   # Shared utilities
│   │   ├── constants.py         # App-wide constants
│   │   ├── helpers.py           # General helper functions
│   │   ├── regex.py             # Pre-compiled regex patterns
│   │   └── validators.py        # File & input validation
│   └── main.py                  # FastAPI application factory
├── frontend/                    # Streamlit frontend
│   ├── app.py                   # Entry point
│   └── pages/                   # Multi-page app
│       ├── 1_Upload.py          # Resume upload page
│       ├── 2_Analysis.py        # Analysis results page
│       ├── 3_Dashboard.py       # Analytics dashboard
│       └── 4_Report.py          # Report download page
├── tests/                       # Test suite
│   ├── conftest.py              # Shared fixtures
│   ├── api/                     # API endpoint tests
│   ├── ats/                     # ATS engine tests
│   ├── parser/                  # Parser tests
│   ├── services/                # Service tests
│   └── integration/             # Integration tests
├── logs/                        # Application logs (auto-created)
├── .env.example                 # Environment variable template
├── .gitignore                   # Git ignore rules
├── pyproject.toml               # Tool configuration (ruff, mypy, pytest)
├── requirements.txt             # Production dependencies
├── requirements-dev.txt         # Dev/test dependencies
├── run.py                       # Server entry point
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
# Edit .env with your settings (LLM API key, etc.)
```

### 5. Start the Backend

```bash
python run.py
# or
uvicorn app.main:app --reload
```

The API will be available at: **http://localhost:8000**
- Swagger Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 6. Start the Frontend

```bash
streamlit run frontend/app.py
```

The frontend will be available at: **http://localhost:8501**

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/health` | Health check |
| POST | `/api/v1/analyze` | Analyze resume (coming soon) |
| POST | `/api/v1/analyze/with-jd` | Analyze with job description (coming soon) |
| POST | `/api/v1/report` | Generate PDF report (coming soon) |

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
| `UPLOAD_MAX_SIZE_MB` | 10 | Max upload file size (MB) |
| `ALLOWED_EXTENSIONS` | [".pdf", ".docx"] | Allowed file types |
| `LLM_PROVIDER` | openai | AI provider |
| `LLM_API_KEY` | | API key for LLM provider |
| `LLM_MODEL` | gpt-4o-mini | LLM model name |
| `LOG_LEVEL` | INFO | Logging level |
| `LOG_FILE` | logs/ats_scorer.log | Log file path |
| `CORS_ORIGINS` | ["http://localhost:8501"] | Allowed CORS origins |
| `HOST` | 0.0.0.0 | Server host |
| `PORT` | 8000 | Server port |

## Architecture

The project follows **Clean Architecture** principles:

```
API Layer → Services Layer → Domain Modules
     ↑            ↑               ↑
  Schemas    Orchestration    Parsers / ATS Engine / AI / Reports
```

- **API Layer**: HTTP request handling, input validation, response formatting
- **Services Layer**: Pipeline orchestration (no business logic)
- **Parsers**: Resume file parsing (PDF, DOCX)
- **ATS Engine**: Multi-category resume scoring
- **AI Module**: LLM-powered improvement suggestions
- **Reports**: PDF report and chart generation
- **Core**: Configuration, logging, and error handling (shared)

## License

MIT
