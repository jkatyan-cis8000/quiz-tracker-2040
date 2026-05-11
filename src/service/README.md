# Service Layer

Business logic for quiz execution and scoring.

## Purpose

This layer contains the core business rules: how quizzes are run, how
answers are evaluated, and how scores are calculated.

## Allowed Imports

- `types`
- `config`
- `repo`
- `providers`
- `service`

## Files

- `quiz_engine.py` - QuizRunner: orchestrate quiz execution
- `scoring.py` - ScoreCalculator: compute scores from answers
