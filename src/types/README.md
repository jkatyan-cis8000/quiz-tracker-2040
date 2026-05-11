# Types Layer

Pure type definitions for the quiz domain. No logic or behavior.

## Purpose

This layer contains only dataclasses and type aliases that represent the
domain concepts. These types are immutable and have no methods beyond
initialization and string representation.

## Allowed Imports

- `types` only

## Files

- `quiz.py` - Quiz, Question, Answer, Score types
- `config.py` - AppConfig, QuestionBankConfig types
