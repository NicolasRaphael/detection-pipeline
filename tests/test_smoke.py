"""Smoke tests for package layout and import integrity."""

from src import pipeline


def test_pipeline_package_imports() -> None:
    assert isinstance(pipeline.__version__, str)
    assert pipeline.__version__ != ""
