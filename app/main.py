from __future__ import annotations

import asyncio
from typing import Any

from fastapi import FastAPI, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.config import settings
from app.models import Person
from app.services import DiscworldApiError, get_api_client

app = FastAPI(title=settings.app_name)
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")


def _matches_filters(person: Person, query: str | None, profession_name: str | None, profession_lookup: dict[str, str]) -> bool:
    if query:
        haystack = " ".join(
            filter(
                None,
                [
                    person.forename,
                    person.surname,
                    person.gender or "",
                ],
            )
        ).lower()
        if query.lower() not in haystack:
            return False

    if profession_name:
        lower_profession = profession_name.lower()
        resolved = [profession_lookup.get(url, "") for url in person.profession]
        if lower_profession not in [name.lower() for name in resolved]:
            return False

    return True


@app.get("/", response_class=HTMLResponse)
async def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"app_name": settings.app_name},
    )


@app.get("/persons", response_class=HTMLResponse)
async def person_list(
    request: Request,
    q: str | None = Query(default=None, description="Filter by name or gender"),
    profession: str | None = Query(default=None, description="Filter by profession name"),
) -> HTMLResponse:
    client = get_api_client()

    try:
        persons = await client.fetch_persons()
        profession_urls = sorted({url for person in persons for url in person.profession})
        profession_records = await asyncio.gather(*(client.fetch_profession(url) for url in profession_urls))
        profession_lookup = {record.url: record.name for record in profession_records}
        profession_names = sorted({record.name for record in profession_records})
        filtered_people = [
            person for person in persons if _matches_filters(person, q, profession, profession_lookup)
        ]
    except DiscworldApiError as exc:
        return templates.TemplateResponse(
            request=request,
            name="error.html",
            context={"message": str(exc), "app_name": settings.app_name},
            status_code=502,
        )

    people_view: list[dict[str, Any]] = []
    for person_record in filtered_people:
        people_view.append(
            {
                "id": person_record.identifier,
                "full_name": person_record.full_name,
                "gender": person_record.gender,
                "date_of_birth": person_record.date_of_birth,
                "date_of_death": person_record.date_of_death,
                "professions": [profession_lookup.get(url, "Unknown") for url in person_record.profession],
            }
        )

    return templates.TemplateResponse(
        request=request,
        name="persons.html",
        context={
            "app_name": settings.app_name,
            "persons": people_view,
            "total_count": len(filtered_people),
            "query": q or "",
            "selected_profession": profession or "",
            "available_professions": profession_names,
        },
    )


@app.get("/persons/{person_id}", response_class=HTMLResponse)
async def person_detail(request: Request, person_id: str) -> HTMLResponse:
    client = get_api_client()

    try:
        person = await client.fetch_person_by_id(person_id)
        professions = await asyncio.gather(*(client.fetch_profession(url) for url in person.profession))
    except DiscworldApiError as exc:
        return templates.TemplateResponse(
            request=request,
            name="error.html",
            context={"message": str(exc), "app_name": settings.app_name},
            status_code=502,
        )

    return templates.TemplateResponse(
        request=request,
        name="person_detail.html",
        context={
            "app_name": settings.app_name,
            "person": person,
            "profession_names": [item.name for item in professions],
        },
    )
