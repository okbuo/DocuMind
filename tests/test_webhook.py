def test_webhook_example():
    res = client.post("/webhooks/example", json={"event": "test"})
    assert res.status_code == 200
