# Approach Notes

## Why FastAPI
FastAPI keeps the project lightweight and quick to understand. For this assignment, it offers a clean way to define the required HTML endpoints while still keeping the code easy to test and easy to run.

## Project structure
- `app/main.py`: FastAPI routes and template rendering
- `app/services.py`: external API access and error handling
- `app/models.py`: small domain models for person and profession data
- `app/templates/`: Jinja2 HTML templates
- `app/static/`: CSS styling
- `tests/`: a minimal example unit test

## Assignment coverage
This solution includes:
- Person List View at `/persons`
- Person Detail View at `/persons/{person_id}`
- Optional filtering by free text and profession on the list page
- Basic API error handling with a dedicated error template

## Assumptions
The Discworld API list endpoint is paginated, so the client walks through all pages before rendering the full list view. Profession values are returned as URLs, so the app resolves those URLs into readable profession names.

## Possible next steps
If more time were available, good next improvements would be:
- response caching
- stronger test coverage with mocked API responses
- pagination in the UI instead of loading the whole list first
- Docker support for one-command local startup
