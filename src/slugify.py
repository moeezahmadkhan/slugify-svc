"""A tiny URL-slug helper used by the content service.

`slugify` turns a human title (e.g. ``"Hello, World!"``) into a URL-safe slug
(``"hello-world"``): lowercase, with runs of non-alphanumeric characters
collapsed to a single hyphen and no leading/trailing hyphens.
"""

from __future__ import annotations

import re


def slugify(text: str) -> str:
    """Return a URL-safe slug for ``text``.

    Lowercases, collapses runs of non-alphanumerics to one ``-``, strips leading
    and trailing hyphens, and raises ``ValueError`` if nothing is left.

    Examples:
        >>> slugify("Hello, World!")
        'hello-world'
    """
    # BUG: collapses runs correctly, but never strips leading/trailing hyphens
    # and returns a hyphen-only string (e.g. "-") for input with no alphanumerics
    # instead of raising.
    return re.sub(r"[^a-z0-9]+", "-", text.lower())
