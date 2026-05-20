def test_search_empty():
    res = client.get("/search?q=anything")
    assert res.status_code == 200
    assert isinstance(res.json(), dict)
