"""Centralized error-handling helpers for the application."""

from __future__ import annotations

import logging
from typing import Any, Callable, TypeVar

logger = logging.getLogger("wininspector")

T = TypeVar("T")


def safe_call(func: Callable[[], T], default: T | None = None) -> T | None:
    """Run a callable and capture exceptions without crashing the caller."""
    try:
        return func()
    except Exception as exc:  # pragma: no cover - defensive logging
        logger.exception("Safe call failed: %s", exc)
        return default
