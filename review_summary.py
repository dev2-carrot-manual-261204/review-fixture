"""Summarize reviewed source files by extension for a fixture report."""

from collections import Counter
from pathlib import PurePosixPath


def count_extensions(paths):
    """Count each distinct path once, grouping extensionless names together."""
    return dict(Counter(PurePosixPath(path).suffix.lower() for path in set(paths)))
