# Testing

Run the built-in test suite from the repository root:

    python -m unittest discover -s tests -v

The tests use temporary directories so they do not modify a real notes file. They cover missing files, note creation, ID assignment, case-insensitive search, invalid titles, and Markdown export.

When adding a feature:
1. Test the normal case.
2. Test empty or missing input.
3. Test invalid data.
4. Use a temporary file or directory for filesystem operations.
