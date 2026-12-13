"""efsa.artifacts.python.aicq-common - Top-level package."""

__version__ = "0.0.1"  # This will be updated by inject_tag_version.py from Git tags

from python_aicq_common import llm as llm
from python_aicq_common import model as model

__all__ = ["llm", "model"]
