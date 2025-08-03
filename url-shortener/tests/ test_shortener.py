import pytest
from app.main import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_health(client):
    res = client.get('/')
    assert res.status_code == 200

def test_shorten_and_redirect(client):
    res = client.post('/api/shorten', json={"url": "https://example.com"})
    assert res.status_code == 200
    data = res.get_json()
    short_code = data['short_code']

    # Test redirect
    redirect_res = client.get(f'/{short_code}')
    assert redirect_res.status_code == 302

    # Test stats
    stats_res = client.get(f'/api/stats/{short_code}')
    assert stats_res.status_code == 200
    stats = stats_res.get_json()
    assert stats['clicks'] == 1
