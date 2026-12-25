from importlib.metadata import version


def test_get_version():
    assert version("knowledge-brain") == "0.1.0"
