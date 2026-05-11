import json
from pathlib import Path

from src.types.config import AppConfig, QuestionBankConfig


def load_config(config_path: str = "config.json") -> AppConfig:
    """Load configuration from JSON file."""
    path = Path(config_path)
    if path.exists():
        with open(path, "r") as f:
            data = json.load(f)
        return AppConfig(
            show_correct_answers=data.get("show_correct_answers", False),
            max_questions=data.get("max_questions", 10),
            default_points=data.get("default_points", 10),
        )
    return AppConfig(
        show_correct_answers=False,
        max_questions=10,
        default_points=10,
    )


def load_question_bank_config(bank_path: str = "question_banks") -> QuestionBankConfig:
    """Load question bank configuration."""
    return QuestionBankConfig(
        path=bank_path,
        format="json",
    )
