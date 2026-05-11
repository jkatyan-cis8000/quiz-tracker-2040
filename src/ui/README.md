# UI Layer

User-facing surfaces: CLI interface.

## Purpose

This layer handles user interaction: displaying questions, getting input,
showing results. It may call into service layer but should not contain
business logic.

## Allowed Imports

- `types`
- `config`
- `service`
- `runtime`
- `providers`
- `ui`

## Files

- `cli.py` - CLI user interface: display, input, results
