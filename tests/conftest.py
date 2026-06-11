import pytest
from app.main import app, MOCK_DATA
import copy


@pytest.fixture
def flask_app():
    app.config['TESTING'] = True
    yield app
    app.config['TESTING'] = False


@pytest.fixture
def client(flask_app):
    with flask_app.test_client() as test_client:
        yield test_client


@pytest.fixture
def app_context(flask_app):
    with flask_app.app_context():
        yield flask_app


@pytest.fixture
def backup_mock_data():
    original = copy.deepcopy(MOCK_DATA)
    yield
    MOCK_DATA.clear()
    MOCK_DATA.update(original)
