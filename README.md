# Tip splitter

Splits a restaurant bill between friends, tip included. Each share is rounded up
to the cent so the group always covers the bill. Practice project.

Run the tests with `pytest -q`.

## Contributing

Thanks for helping out!

### How to contribute

1. Open an issue first using one of the templates.
2. Create a branch from main.
3. Add or update tests in `tests/` for your change.
4. Run `pytest -q` and make sure every test passes.
5. Open a pull request and fill in the checklist.

### Style

- Keep money maths in `Decimal`, never floats.
- Shares always round up to the cent.
