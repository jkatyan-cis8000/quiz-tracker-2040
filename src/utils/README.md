# Utils Layer

Pure helper functions with no domain logic.

## Purpose

This layer contains utility functions that are generic and reusable across
layers. These functions must not import any internal modules (only standard
library and types from `types/` if needed for type conversions).

## Allowed Imports

- `utils` only

## Files

- `input.py` - Input parsing functions
- `format.py` - Output formatting functions
