import pytest


@pytest.fixture
def sample_data():
    return {"items": [1, 2, 3, 4, 5]}


def test_sum(sample_data):
    assert sum(sample_data["items"]) == 15
