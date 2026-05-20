def test_upload_endpoint():
    with open("tests/sample.pdf", "wb") as f:
        f.write(b"%PDF-1.4 sample")
    with open("tests/sample.pdf", "rb") as f:
        res = client.post("/documents/upload", files={"file": ("sample.pdf", f, "application/pdf")})
    assert res.status_code == 200
