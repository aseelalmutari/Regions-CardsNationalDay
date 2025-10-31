import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index_status_code(client):
    """Test that the index page returns 200."""
    rv = client.get('/')
    assert rv.status_code == 200
    assert 'المناطق الإدارية' in rv.data.decode('utf-8')

def test_regions_map_status_code(client):
    """Test that the regions map page returns 200."""
    rv = client.get('/regions-map')
    assert rv.status_code == 200

def test_rtl_in_html(client):
    """Test that the pages have RTL direction."""
    rv = client.get('/')
    assert 'dir="rtl"' in rv.data.decode('utf-8')
    assert 'lang="ar"' in rv.data.decode('utf-8')
