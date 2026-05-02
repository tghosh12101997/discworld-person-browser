from __future__ import annotations

from functools import lru_cache
from typing import Any
from urllib.parse import urljoin

import httpx

from app.config import settings
from app.models import Person, Profession


class DiscworldApiError(RuntimeError):
    """Raised when the Discworld API cannot be reached or returns invalid data."""


class DiscworldApiClient:
    def __init__(self, base_api_url: str, timeout_seconds: float = 10.0) -> None:
        self.base_api_url = base_api_url.rstrip("/") + "/"
        self.timeout_seconds = timeout_seconds

    async def _get_json(self, url: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        try:
            async with httpx.AsyncClient(timeout=self.timeout_seconds, follow_redirects=True) as client:
                response = await client.get(url, params=params, headers={"Accept": "application/json"})
                response.raise_for_status()
                payload = response.json()
                if not isinstance(payload, dict):
                    raise DiscworldApiError("API response was not a JSON object.")
                return payload
        except httpx.HTTPError as exc:
            raise DiscworldApiError(f"Discworld API request failed: {exc}") from exc
        except ValueError as exc:
            raise DiscworldApiError("Discworld API returned invalid JSON.") from exc

    async def fetch_persons(self) -> list[Person]:
        results: list[Person] = []
        next_url: str | None = self.base_api_url

        while next_url:
            payload = await self._get_json(next_url)
            page_results = payload.get("results", [])
            if not isinstance(page_results, list):
                raise DiscworldApiError("Unexpected list response structure.")
            results.extend(Person.from_api(item) for item in page_results if isinstance(item, dict))
            next_candidate = payload.get("next")
            next_url = str(next_candidate) if next_candidate else None

        return results

    async def fetch_person_by_id(self, person_id: str) -> Person:
        person_url = urljoin(self.base_api_url, f"{person_id}/")
        payload = await self._get_json(person_url)
        return Person.from_api(payload)

    async def fetch_profession(self, profession_url: str) -> Profession:
        payload = await self._get_json(profession_url)
        return Profession(url=payload.get("url", profession_url), name=payload.get("name", "Unknown"))


@lru_cache(maxsize=1)
def get_api_client() -> DiscworldApiClient:
    return DiscworldApiClient(
        base_api_url=settings.base_api_url,
        timeout_seconds=settings.request_timeout_seconds,
    )
