import pytest
from app.main import app, MOCK_DATA
import copy


@pytest.fixture
def flask_app():
    app.config['TESTING'] = True
    return app


@pytest.fixture
def client(flask_app):
    return flask_app.test_client()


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
