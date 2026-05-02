# Discworld Persons Explorer

A small FastAPI web application built for the programming assignment. It fetches character data from the Discworld API and renders the data through HTML endpoints.

## What the app does
The application provides two required views:

- **Person List View** at `/persons`
- **Person Detail View** at `/persons/{person_id}`

The list page shows persons fetched from the Discworld API and links each person to a dedicated detail page. The list page also includes an optional filter by text and profession.

## What data it works with
The app uses the Discworld API person endpoint and, when needed, resolves profession URLs to readable profession names.

Primary API used:
- `https://discworld.acdh-dev.oeaw.ac.at/api/sample_project.person/`

## Tech stack
- Python 3.11+
- FastAPI
- Jinja2 templates
- HTTPX for external API calls
- Uvicorn as the ASGI server
- Pytest for a minimal example test

## Project structure
```text
.
├── app
│   ├── config.py
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   ├── static
│   │   └── css
│   │       └── styles.css
│   └── templates
│       ├── base.html
│       ├── error.html
│       ├── index.html
│       ├── person_detail.html
│       └── persons.html
├── docs
│   └── approach.md
├── tests
│   └── test_models.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Setup and run
### 1. Create a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Optional environment configuration
Copy `.env.example` to `.env` and adjust values if needed.

Example:
```bash
cp .env.example .env
```

### 4. Start the application
```bash
uvicorn app.main:app --reload
```

Then open:
- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/persons`

## Running tests
```bash
pytest
```

## Implementation notes
- The list endpoint in the external API is paginated. This app follows all pages so the list view can show all persons.
- Profession values come back as URLs, so the app resolves them to human-readable names.
- If the external API is temporarily unavailable, the app renders a simple error page instead of crashing.

## AI usage disclosure
AI was used as a supporting tool for initial scaffolding and documentation assistance. The application logic, review, refinement, testing, and final submission were completed and validated by the author.

## Possible future improvements
- add caching for profession lookups
- add mocked integration tests
- move filtering and pagination more efficiently into API requests if the upstream API contract is expanded
- add Docker support
