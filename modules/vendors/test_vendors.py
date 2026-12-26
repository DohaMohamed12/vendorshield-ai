def test_vendor_isolation(client, login):
    login(client, "vendor1")
    assert client.get("/api/vendors/1").status_code == 200
    assert client.get("/api/vendors/2").status_code == 403
