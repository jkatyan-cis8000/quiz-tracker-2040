# Architecture

## Layers

### `src/types/`
Pure type definitions for the domain. No logic.
- `__init__.py` - Exports all types
- `quiz.py` - Quiz, Question, Answer, Score types
- `config.py` - AppConfig, QuestionBankConfig types

### `src/config/`
Constants, settings, environment.
- `__init__.py` - Configuration loading
- `defaults.py` - Default values (max_questions, default_points, etc.)

### `src/utils/`
Pure helpers; no domain logic, no internal imports.
- `__init__.py` - Utility exports
- `input.py` - Safe input parsing functions
- `format.py` - Output formatting (score display, answer display)

### `src/providers/`
Cross-cutting concerns: logging, flags, external services.
- `__init__.py` - Provider exports
- `logging.py` - Logger setup

### `src/repo/`
Data access - file-based question bank storage.
- `__init__.py` - Repo exports
- `question_bank.py` - Load/save question banks from JSON files

### `src/service/`
Business logic - quiz execution, scoring, question presentation.
- `__init__.py` - Service exports
- `quiz_engine.py` - QuizRunner: present questions, track answers, calculate score
- `scoring.py` - ScoreCalculator: point calculation logic

### `src/runtime/`
App lifecycle, orchestration, wiring.
- `__init__.py` - Runtime exports
- `app.py` - Main application entry point, orchestrates ui → service → repo

### `src/ui/`
User-facing surfaces - CLI interface.
- `__init__.py` - UI exports
- `cli.py` - CLI user interface: display questions, get answers, show results

## Module Responsibilities

### types/quiz.py
- `Question` (dataclass): id, text, type (mcq/short), options (list), correct_answer, points
- `Quiz` (dataclass): title, description, questions (list[Question])
- `Answer` (dataclass): question_id, user_answer, is_correct, points_earned
- `Score` (dataclass): total_points, correct_count, question_count

### types/config.py
- `AppConfig` (dataclass): show_correct_answers, max_questions, default_points
- `QuestionBankConfig` (dataclass): path, format

### config/defaults.py
- Default AppConfig values
- Default QuestionBankConfig values

### utils/input.py
- `parse_bool()` - Parse yes/no/true/false
- `parse_int()` - Parse integers with validation
- `parse_string()` - Parse and strip strings

### utils/format.py
- `format_score()` - Display score summary
- `format_question()` - Display question with options
- `format_answer_result()` - Display answer feedback

### providers/logging.py
- `setup_logger()` - Configure logging
- `get_logger()` - Get logger instance

### repo/question_bank.py
- `load_question_bank()` - Load JSON file, parse into Quiz
- `save_question_bank()` - Save Quiz to JSON file
- `list_question_banks()` - List available banks

### service/quiz_engine.py
- `QuizRunner` class:
  - `__init__(quiz, config)` - Initialize with quiz and config
  - `run()` - Execute quiz: present questions, collect answers
  - `get_results()` - Return Score

### service/scoring.py
- `ScoreCalculator` class:
  - `calculate()` - Compute score from answers
  - `adjust_for_difficulty()` - Optional point adjustment

### runtime/app.py
- `Application` class:
  - `__init__()` - Wire up repo, service, ui
  - `run()` - Main entry point
  - `load_config()` - Load AppConfig
  - `load_quiz()` - Load quiz from repo

### ui/cli.py
- `CLI` class:
  - `display_question()` - Show question and options
  - `get_user_answer()` - Parse user input
  - `display_result()` - Show final score
  - `display_correct_answers()` - Show correct answers if enabled

## Import Rules

- `types` may import only from `types`
- `config` may import from `types`, `config`
- `utils` may import only from `utils`
- `providers` may import from `types`, `config`, `utils`, `providers`
- `repo` may import from `types`, `config`, `repo`
- `service` may import from `types`, `config`, `repo`, `providers`, `service`
- `runtime` may import from `types`, `config`, `repo`, `service`, `providers`, `runtime`
- `ui` may import from `types`, `config`, `service`, `runtime`, `providers`, `ui`

## Entry Points

- `main.py` at repo root imports `runtime.app.Application` and calls `run()`
- `main.py` parses CLI args for question bank path and show-correct-answers flag
