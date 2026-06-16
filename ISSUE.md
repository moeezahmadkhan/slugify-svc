# Bug: `slugify` leaves stray hyphens and never rejects empty slugs

`src/slugify.py::slugify` builds a URL slug, but it has two defects:

1. **Leading/trailing hyphens.** `slugify("Hello!")` returns `"hello-"` and
   `slugify("  Hello  ")` returns `"-hello-"`. Surrounding non-alphanumerics
   should be stripped so the slug has no leading or trailing `-`.
2. **No empty-slug guard.** `slugify("!!!")` returns `"-"` instead of raising.
   When the input has no alphanumeric characters the result is meaningless and
   should raise `ValueError`.

### Expected behaviour
- Strip leading/trailing hyphens (`"Hello!"` -> `"hello"`).
- Raise `ValueError` when the resulting slug would be empty.
- Keep lowercasing and run-collapsing (unchanged).

`tests/test_slugify.py` already encodes the desired behaviour; the last three
tests fail today.

### Acceptance
`pytest` is green and the public signature of `slugify` is unchanged.
