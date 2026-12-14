# AI Lessons Learned — Programming Test

This page captures what I learned while building, modernizing, and testing **programming-test** with AI coding tools.

## Key Takeaways

- Refactoring legacy exercises with AI made each module both directly runnable as a script and cleanly importable for automated tests.
- Securing the MySQL demo (parameterized queries and environment-based credentials) turned an old scratchpad into a safe reference implementation.
- Small, isolated exercises are ideal for verifying AI-generated edge-case tests quickly.

## Workflow Notes

- I keep verification automated (unit tests, linters, or offline checks) so AI-assisted changes are validated objectively rather than by eye.
- I review security-sensitive paths—credentials, proxy headers, serialization, and file I/O—explicitly before publishing a repository.
