def test_posts_page(client):
    response = client.get("/posts/")
    assert response.status_code == 200
