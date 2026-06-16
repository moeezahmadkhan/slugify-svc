"""Behavioural spec for ``slugify``.

The first three tests already pass. The last three describe behaviour the
function is *supposed* to have but currently does not — they fail today and
document the bug filed in ISSUE.md.
"""

import pytest

from src.slugify import slugify


# --- already-passing baseline -------------------------------------------------

def test_basic_title():
    assert slugify("Hello World") == "hello-world"


def test_collapses_internal_runs():
    assert slugify("a   b") == "a-b"


def test_lowercases():
    assert slugify("ABC") == "abc"


# --- currently failing: the bug to fix ---------------------------------------

def test_strips_surrounding_whitespace():
    assert slugify("  Hello  ") == "hello"


def test_strips_trailing_punctuation():
    assert slugify("Hello!") == "hello"


def test_rejects_empty_slug():
    with pytest.raises(ValueError):
        slugify("!!!")
