from dataclasses import dataclass


@dataclass
class AppConfig:
    show_correct_answers: bool
    max_questions: int
    default_points: int


@dataclass
class QuestionBankConfig:
    path: str
    format: str
