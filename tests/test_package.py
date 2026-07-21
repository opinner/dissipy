from __future__ import annotations

import importlib.metadata

import dissipy as m


def test_version() -> None:
    assert importlib.metadata.version("dissipy") == m.__version__
