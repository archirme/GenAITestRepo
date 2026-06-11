import pytest
from app.main import app, MOCK_DATA
import copy


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture
def backup_mock_data():
    original = copy.deepcopy(MOCK_DATA)
    yield
    MOCK_DATA.clear()
    MOCK_DATA.update(original)


class TestEventRetrieval:
    def test_retrieve_sessions_for_date(self, client):
        response = client.get('/api/events?date=2026-06-11')
        json_data = response.get_json()
        sessions = json_data['events']['sessions']

        assert len(sessions) > 0
        assert all(s['type'] == 'session' for s in sessions)

    def test_retrieve_tasks_for_date(self, client):
        response = client.get('/api/events?date=2026-06-11')
        json_data = response.get_json()
        tasks = json_data['events']['tasks']

        assert len(tasks) > 0
        assert all(t['type'] == 'task' for t in tasks)
        assert all(t['status'] in ['pending', 'completed'] for t in tasks)

    def test_retrieve_reminders_for_date(self, client):
        response = client.get('/api/events?date=2026-06-11')
        json_data = response.get_json()
        reminders = json_data['events']['reminders']

        assert len(reminders) > 0
        assert all(r['type'] == 'reminder' for r in reminders)

    def test_retrieve_multiple_dates(self, client):
        dates = ['2026-06-11', '2026-06-12']
        for date in dates:
            response = client.get(f'/api/events?date={date}')
            assert response.status_code == 200
            json_data = response.get_json()
            assert json_data['date'] == date


class TestEventCreation:
    def test_create_session(self, client, backup_mock_data):
        new_session = {
            'date': '2026-06-18',
            'type': 'sessions',
            'event': {
                'id': 10,
                'title': 'Planning Session',
                'time': '11:00 AM',
                'duration': '2 hours',
                'type': 'session'
            }
        }
        client.post('/api/events', json=new_session)

        response = client.get('/api/events?date=2026-06-18')
        json_data = response.get_json()
        assert any(s['title'] == 'Planning Session' for s in json_data['events']['sessions'])

    def test_create_task(self, client, backup_mock_data):
        new_task = {
            'date': '2026-06-19',
            'type': 'tasks',
            'event': {
                'id': 11,
                'title': 'Deploy to production',
                'status': 'pending',
                'type': 'task'
            }
        }
        client.post('/api/events', json=new_task)

        response = client.get('/api/events?date=2026-06-19')
        json_data = response.get_json()
        assert any(t['title'] == 'Deploy to production' for t in json_data['events']['tasks'])

    def test_create_reminder(self, client, backup_mock_data):
        new_reminder = {
            'date': '2026-06-20',
            'type': 'reminders',
            'event': {
                'id': 12,
                'title': 'Birthday party',
                'time': '7:00 PM',
                'type': 'reminder'
            }
        }
        client.post('/api/events', json=new_reminder)

        response = client.get('/api/events?date=2026-06-20')
        json_data = response.get_json()
        assert any(r['title'] == 'Birthday party' for r in json_data['events']['reminders'])

    def test_add_multiple_events_same_date(self, client, backup_mock_data):
        date = '2026-06-25'

        event1 = {
            'date': date,
            'type': 'tasks',
            'event': {'id': 20, 'title': 'Task 1', 'status': 'pending', 'type': 'task'}
        }
        event2 = {
            'date': date,
            'type': 'tasks',
            'event': {'id': 21, 'title': 'Task 2', 'status': 'pending', 'type': 'task'}
        }

        client.post('/api/events', json=event1)
        client.post('/api/events', json=event2)

        response = client.get(f'/api/events?date={date}')
        json_data = response.get_json()
        assert len(json_data['events']['tasks']) == 2


class TestEventData:
    def test_session_has_required_fields(self, client):
        response = client.get('/api/events?date=2026-06-11')
        json_data = response.get_json()
        session = json_data['events']['sessions'][0]

        assert 'id' in session and isinstance(session['id'], int)
        assert 'title' in session and isinstance(session['title'], str)
        assert 'time' in session and isinstance(session['time'], str)
        assert 'duration' in session and isinstance(session['duration'], str)
        assert 'type' in session and session['type'] == 'session'

    def test_task_has_required_fields(self, client):
        response = client.get('/api/events?date=2026-06-11')
        json_data = response.get_json()
        task = json_data['events']['tasks'][0]

        assert 'id' in task and isinstance(task['id'], int)
        assert 'title' in task and isinstance(task['title'], str)
        assert 'status' in task and task['status'] in ['pending', 'completed']
        assert 'type' in task and task['type'] == 'task'

    def test_reminder_has_required_fields(self, client):
        response = client.get('/api/events?date=2026-06-11')
        json_data = response.get_json()
        reminder = json_data['events']['reminders'][0]

        assert 'id' in reminder and isinstance(reminder['id'], int)
        assert 'title' in reminder and isinstance(reminder['title'], str)
        assert 'time' in reminder and isinstance(reminder['time'], str)
        assert 'type' in reminder and reminder['type'] == 'reminder'


class TestDateHandling:
    def test_date_returned_in_response(self, client):
        dates = ['2026-06-11', '2026-06-12', '2026-06-15']
        for date in dates:
            response = client.get(f'/api/events?date={date}')
            json_data = response.get_json()
            assert json_data['date'] == date

    def test_events_structure_consistency(self, client):
        response = client.get('/api/events?date=2026-06-11')
        json_data = response.get_json()

        assert isinstance(json_data['events']['sessions'], list)
        assert isinstance(json_data['events']['tasks'], list)
        assert isinstance(json_data['events']['reminders'], list)


class TestResponseFormat:
    def test_api_response_is_valid_json(self, client):
        response = client.get('/api/events')
        assert response.is_json

    def test_success_response_format(self, client):
        response = client.post('/api/events', json={
            'date': '2026-06-30',
            'type': 'sessions',
            'event': {'id': 1, 'title': 'Test', 'time': '1:00 PM', 'duration': '30 mins', 'type': 'session'}
        })
        json_data = response.get_json()
        assert 'success' in json_data
        assert 'message' in json_data

    def test_http_status_codes(self, client):
        get_response = client.get('/api/events?date=2026-06-11')
        assert get_response.status_code == 200

        post_response = client.post('/api/events', json={
            'date': '2026-07-05',
            'type': 'tasks',
            'event': {'id': 1, 'title': 'Test', 'status': 'pending', 'type': 'task'}
        })
        assert post_response.status_code == 201
