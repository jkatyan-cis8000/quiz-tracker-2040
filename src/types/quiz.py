from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Question:
    id: str
    text: str
    type: str
    options: List[str]
    correct_answer: str
    points: int


@dataclass
class Quiz:
    title: str
    description: str
    questions: List[Question]


@dataclass
class Answer:
    question_id: str
    user_answer: str
    is_correct: bool
    points_earned: int


@dataclass
class Score:
    total_points: int
    correct_count: int
    question_count: int
