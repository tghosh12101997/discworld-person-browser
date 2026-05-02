from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class Profession:
    url: str
    name: str


@dataclass(slots=True)
class Person:
    url: str
    forename: str
    surname: str
    gender: str | None
    date_of_birth: str | None
    date_of_death: str | None
    profession: list[str]

    @property
    def full_name(self) -> str:
        name = f"{self.forename} {self.surname}".strip()
        return name or "Unknown person"

    @property
    def identifier(self) -> str:
        return self.url.rstrip("/").split("/")[-1]

    @classmethod
    def from_api(cls, payload: dict[str, Any]) -> "Person":
        return cls(
            url=payload.get("url", ""),
            forename=payload.get("forename", ""),
            surname=payload.get("surname", ""),
            gender=payload.get("gender") or None,
            date_of_birth=payload.get("date_of_birth"),
            date_of_death=payload.get("date_of_death"),
            profession=payload.get("profession", []) or [],
        )
