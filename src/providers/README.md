# Providers Layer

Cross-cutting concerns: logging, telemetry, connectors.

## Purpose

This layer provides services that cut across multiple layers. These are
typically stateful services or wrappers around external systems.

## Allowed Imports

- `types`
- `config`
- `utils`
- `providers`

## Files

- `logging.py` - Logger setup and configuration
