# Repo Layer

Data access: file-based question bank storage.

## Purpose

This layer handles reading and writing quiz data. It converts between
serialized formats (JSON) and domain types.

## Allowed Imports

- `types`
- `config`
- `repo`

## Files

- `question_bank.py` - Load/save question banks from JSON files
