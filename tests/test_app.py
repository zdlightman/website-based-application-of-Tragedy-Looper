import pytest
from app import create_app

@pytest.fixture
def app():
    """Create and configure a new app instance for each test."""
    app = create_app({
        'TESTING': True,
        'SECRET_KEY': 'test-key'
    })
    return app

@pytest.fixture
def client(app):
    """A test client for the app."""
    return app.test_client()

def test_home_page(client):
    """Test that the home page loads successfully."""
    response = client.get('/')
    assert response.status_code == 200
    assert b'Tragedy Looper' in response.data

def test_health_check(client):
    """Test the health check endpoint."""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json['status'] == 'healthy'

def test_game_state_api(client):
    """Test the game state API endpoint."""
    response = client.get('/api/game-state')
    assert response.status_code == 200
    data = response.json
    assert 'current_loop' in data
    assert 'current_day' in data
    assert 'tragedy_triggered' in data
    assert 'player_name' in data
    assert 'prevention_attempts' in data

def test_action_api(client):
    """Test the action API endpoint."""
    with client.session_transaction() as sess:
        # Initialize a fresh game state for testing
        sess['game_state'] = {
            'current_loop': 1,
            'current_day': 1,
            'max_days': 8,
            'tragedy_triggered': False,
            'player_name': 'Test Player',
            'prevention_attempts': 0,
            'max_prevention_attempts': 3
        }
    
    response = client.post('/api/action', 
                         json={'action': 'test', 'target': 'test-target'})
    
    if response.status_code != 200:
        print(f"Action API Response status: {response.status_code}")
        print(f"Action API Response data: {response.get_json()}")
    
    assert response.status_code == 200
    data = response.json
    assert 'success' in data
    assert data['success'] == True
    assert 'message' in data

def test_loop_reset_api(client):
    """Test the loop reset API endpoint."""
    with client.session_transaction() as sess:
        # Initialize a fresh game state for testing
        sess['game_state'] = {
            'current_loop': 1,
            'current_day': 1,
            'max_days': 8,
            'tragedy_triggered': False,
            'player_name': 'Test Player',
            'prevention_attempts': 0,
            'max_prevention_attempts': 3
        }
    
    response = client.post('/api/loop-reset')
    
    if response.status_code != 200:
        print(f"Loop Reset API Response status: {response.status_code}")
        print(f"Loop Reset API Response data: {response.get_json()}")
    
    assert response.status_code == 200
    data = response.json
    assert 'result' in data
    assert data['result'] == 'loop_reset'
    assert 'new_loop' in data
    assert 'new_day' in data 