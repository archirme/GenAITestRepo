import pytest
from app.main import app, MOCK_DATA
from datetime import datetime


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestDashboardRoutes:
    def test_dashboard_page_loads(self, client):
        response = client.get('/')
        assert response.status_code == 200
        assert b'Event Dashboard' in response.data
        assert b'datepicker' in response.data

    def test_dashboard_contains_sections(self, client):
        response = client.get('/')
        assert b'Sessions' in response.data
        assert b'Tasks' in response.data
        assert b'Reminders' in response.data

    def test_dashboard_includes_dependencies(self, client):
        response = client.get('/')
        assert b'cdn.tailwindcss.com' in response.data
        assert b'date-fns' in response.data
        assert b'shadcn-ui' in response.data


class TestAPIEndpoints:
    def test_get_events_default_date(self, client):
        response = client.get('/api/events')
        assert response.status_code == 200
        json_data = response.get_json()
        assert 'date' in json_data
        assert 'events' in json_data
        assert 'sessions' in json_data['events']
        assert 'tasks' in json_data['events']
        assert 'reminders' in json_data['events']

    def test_get_events_specific_date(self, client):
        response = client.get('/api/events?date=2026-06-11')
        assert response.status_code == 200
        json_data = response.get_json()
        assert json_data['date'] == '2026-06-11'
        assert isinstance(json_data['events']['sessions'], list)
        assert isinstance(json_data['events']['tasks'], list)
        assert isinstance(json_data['events']['reminders'], list)

    def test_get_events_with_data(self, client):
        response = client.get('/api/events?date=2026-06-11')
        json_data = response.get_json()
        events = json_data['events']

        assert len(events['sessions']) == 2
        assert events['sessions'][0]['title'] == 'Team Standup'
        assert events['sessions'][1]['title'] == 'Design Review'

        assert len(events['tasks']) == 2
        assert events['tasks'][0]['title'] == 'Complete project proposal'
        assert events['tasks'][1]['title'] == 'Review pull requests'

        assert len(events['reminders']) == 1
        assert events['reminders'][0]['title'] == 'Client call'

    def test_get_events_empty_date(self, client):
        response = client.get('/api/events?date=2026-06-13')
        assert response.status_code == 200
        json_data = response.get_json()
        assert json_data['date'] == '2026-06-13'
        assert json_data['events']['sessions'] == []
        assert json_data['events']['tasks'] == []
        assert json_data['events']['reminders'] == []

    def test_get_events_date_format(self, client):
        response = client.get('/api/events?date=2026-06-12')
        assert response.status_code == 200
        json_data = response.get_json()
        assert json_data['date'] == '2026-06-12'

    def test_add_event_success(self, client):
        new_event = {
            'date': '2026-06-15',
            'type': 'sessions',
            'event': {
                'id': 99,
                'title': 'New Meeting',
                'time': '3:00 PM',
                'duration': '1 hour',
                'type': 'session'
            }
        }
        response = client.post('/api/events', json=new_event)
        assert response.status_code == 201
        json_data = response.get_json()
        assert json_data['success'] is True
        assert 'Event added' in json_data['message']

    def test_add_event_new_date(self, client):
        new_event = {
            'date': '2026-06-20',
            'type': 'tasks',
            'event': {
                'id': 100,
                'title': 'New Task',
                'status': 'pending',
                'type': 'task'
            }
        }
        response = client.post('/api/events', json=new_event)
        assert response.status_code == 201

        get_response = client.get('/api/events?date=2026-06-20')
        json_data = get_response.get_json()
        assert len(json_data['events']['tasks']) == 1
        assert json_data['events']['tasks'][0]['title'] == 'New Task'

    def test_add_event_creates_date_if_missing(self, client):
        test_date = '2026-07-01'
        assert test_date not in MOCK_DATA

        new_event = {
            'date': test_date,
            'type': 'reminders',
            'event': {
                'id': 101,
                'title': 'Test Reminder',
                'time': '5:00 PM',
                'type': 'reminder'
            }
        }
        response = client.post('/api/events', json=new_event)
        assert response.status_code == 201
        assert test_date in MOCK_DATA


class TestEventStructure:
    def test_session_structure(self, client):
        response = client.get('/api/events?date=2026-06-11')
        json_data = response.get_json()
        session = json_data['events']['sessions'][0]

        required_fields = ['id', 'title', 'time', 'duration', 'type']
        for field in required_fields:
            assert field in session

    def test_task_structure(self, client):
        response = client.get('/api/events?date=2026-06-11')
        json_data = response.get_json()
        task = json_data['events']['tasks'][0]

        required_fields = ['id', 'title', 'status', 'type']
        for field in required_fields:
            assert field in task

    def test_reminder_structure(self, client):
        response = client.get('/api/events?date=2026-06-11')
        json_data = response.get_json()
        reminder = json_data['events']['reminders'][0]

        required_fields = ['id', 'title', 'time', 'type']
        for field in required_fields:
            assert field in reminder


class TestErrorHandling:
    def test_invalid_date_format_still_returns_empty(self, client):
        response = client.get('/api/events?date=invalid-date')
        assert response.status_code == 200

    def test_post_invalid_type_still_works(self, client):
        new_event = {
            'date': '2026-06-25',
            'type': 'invalid_type',
            'event': {'id': 1}
        }
        response = client.post('/api/events', json=new_event)
        assert response.status_code == 201


class TestContentType:
    def test_dashboard_returns_html(self, client):
        response = client.get('/')
        assert 'text/html' in response.content_type

    def test_api_returns_json(self, client):
        response = client.get('/api/events')
        assert 'application/json' in response.content_type
