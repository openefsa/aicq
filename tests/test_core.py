"""Tests for efsa.artifacts.python.aicq-common core module."""

from python_aicq_common import __version__
from python_aicq_common.core import hello_world


def test_version():
    """Test that version is defined."""
    assert __version__ is not None
    assert isinstance(__version__, str)


def test_hello_world():
    """Test hello_world function."""
    result = hello_world()
    assert isinstance(result, str)
    assert len(result) > 0
    assert "efsa.artifacts.python.aicq-common" in result
