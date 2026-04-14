def test_create_and_list_books(client):
    payload = {
        "title": "The Pragmatic Programmer",
        "author": "Andrew Hunt",
        "description": "Classic software craftsmanship.",
        "published_year": 1999,
    }

    response = client.post("/api/v1/books", json=payload)
    assert response.status_code == 201
    book = response.json()
    assert book["id"] == 1
    assert book["title"] == payload["title"]

    list_response = client.get("/api/v1/books")
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1
    assert list_response.json()[0]["title"] == payload["title"]
