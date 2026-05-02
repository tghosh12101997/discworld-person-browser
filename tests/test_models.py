from app.models import Person


def test_full_name_joins_forename_and_surname() -> None:
    person = Person(
        url="https://example.com/api/person/1/",
        forename="Samuel",
        surname="Vimes",
        gender="",
        date_of_birth=None,
        date_of_death=None,
        profession=[],
    )

    assert person.full_name == "Samuel Vimes"
    assert person.identifier == "1"
