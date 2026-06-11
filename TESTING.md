# Testing Guide

## Overview

This project includes comprehensive unit tests for the Flask backend API using pytest. The test suite covers:
- Dashboard page functionality
- API endpoint behavior
- Event data structures
- Event creation and retrieval
- Error handling
- Response formats

## Setup

### Install Test Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `pytest` - Testing framework
- `pytest-cov` - Code coverage reporting

## Running Tests

### Run All Tests

```bash
pytest
```

### Run Tests with Verbose Output

```bash
pytest -v
```

### Run Tests with Coverage Report

```bash
pytest --cov=app --cov-report=html
```

This generates a coverage report in `htmlcov/index.html`

### Run Specific Test File

```bash
pytest tests/test_app.py
```

### Run Specific Test Class

```bash
pytest tests/test_app.py::TestDashboardRoutes
```

### Run Specific Test

```bash
pytest tests/test_app.py::TestDashboardRoutes::test_dashboard_page_loads
```

### Run Tests with Markers

```bash
pytest -m unit
```

## Test Structure

### test_app.py

Contains tests for:
- **TestDashboardRoutes**: Dashboard page functionality
- **TestAPIEndpoints**: API endpoint responses
- **TestEventStructure**: Event data structure validation
- **TestErrorHandling**: Error handling and edge cases
- **TestContentType**: Response content types

### test_api.py

Contains tests for:
- **TestEventRetrieval**: Event data retrieval by date
- **TestEventCreation**: Creating new events
- **TestEventData**: Event data field validation
- **TestDateHandling**: Date parameter handling
- **TestResponseFormat**: API response format validation

### conftest.py

Shared pytest fixtures:
- `flask_app` - Flask application instance
- `client` - Flask test client
- `app_context` - Application context
- `backup_mock_data` - Backup and restore mock data

## Test Coverage

### Dashboard Tests (3 tests)
- ✅ Dashboard page loads successfully
- ✅ Dashboard contains Sessions, Tasks, and Reminders sections
- ✅ Dashboard includes required dependencies (Tailwind, date-fns, shadcn-ui)

### API Endpoint Tests (6 tests)
- ✅ GET /api/events with default date
- ✅ GET /api/events with specific date
- ✅ GET /api/events returns correct data
- ✅ GET /api/events returns empty arrays for dates with no events
- ✅ POST /api/events successfully creates events
- ✅ POST /api/events creates date if missing

### Event Structure Tests (3 tests)
- ✅ Session has all required fields
- ✅ Task has all required fields
- ✅ Reminder has all required fields

### Event Retrieval Tests (4 tests)
- ✅ Retrieve sessions for a date
- ✅ Retrieve tasks for a date
- ✅ Retrieve reminders for a date
- ✅ Retrieve events from multiple dates

### Event Creation Tests (4 tests)
- ✅ Create a new session
- ✅ Create a new task
- ✅ Create a new reminder
- ✅ Add multiple events to same date

### Error Handling Tests (2 tests)
- ✅ Invalid date format handling
- ✅ Invalid event type handling

### Data Validation Tests (3 tests)
- ✅ Session data types and values
- ✅ Task data types and values
- ✅ Reminder data types and values

## Example Test Output

```
tests/test_app.py::TestDashboardRoutes::test_dashboard_page_loads PASSED       [  5%]
tests/test_app.py::TestDashboardRoutes::test_dashboard_contains_sections PASSED [ 10%]
tests/test_app.py::TestAPIEndpoints::test_get_events_default_date PASSED      [ 15%]
tests/test_app.py::TestAPIEndpoints::test_get_events_specific_date PASSED     [ 20%]
...

============================== 30 passed in 0.45s ==============================
```

## Continuous Integration

To integrate tests into your CI/CD pipeline:

```yaml
# Example GitHub Actions workflow
- name: Run tests
  run: |
    pip install -r requirements.txt
    pytest --cov=app
```

## Writing New Tests

### Test Naming Convention

- Test files: `test_*.py`
- Test classes: `Test*`
- Test functions: `test_*`

### Example Test

```python
def test_get_events_for_date(client):
    response = client.get('/api/events?date=2026-06-11')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['date'] == '2026-06-11'
```

### Using Fixtures

```python
def test_with_fixture(client, backup_mock_data):
    # Your test code here
    # backup_mock_data ensures MOCK_DATA is restored after test
    pass
```

## Troubleshooting

### ModuleNotFoundError

Ensure the app directory is in the Python path. The tests should be run from the project root:

```bash
cd /path/to/GenAITestRepo
pytest
```

### Import Errors

If you get import errors, make sure:
1. `app/main.py` exists
2. `tests/__init__.py` exists
3. `pytest.ini` is in the project root

### Test Isolation

Tests use fixtures to ensure proper isolation. The `backup_mock_data` fixture restores MOCK_DATA after each test.

## Best Practices

1. **Use Fixtures**: Leverage pytest fixtures for setup and teardown
2. **Test Isolation**: Ensure tests don't depend on each other
3. **Descriptive Names**: Use clear, descriptive test names
4. **One Assertion Per Test**: Keep tests focused on one behavior
5. **Test Edge Cases**: Include tests for empty data, invalid input, etc.
6. **Use Mocking**: Mock external dependencies as needed

## Future Enhancements

- Add integration tests with a test database
- Add API authentication tests
- Add performance/load tests
- Add UI testing with Selenium
- Add API documentation tests
