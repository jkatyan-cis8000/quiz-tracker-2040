import argparse
import sys

from runtime.app import Application


def parse_args():
    parser = argparse.ArgumentParser(description="Quiz Tracker - A trivia quiz application")
    parser.add_argument(
        "--question-bank",
        "-q",
        default="data/questions.json",
        help="Path to question bank JSON file (default: data/questions.json)"
    )
    parser.add_argument(
        "--show-correct-answers",
        action="store_true",
        help="Show correct answers after completing the quiz"
    )
    return parser.parse_args()


def main():
    args = parse_args()
    app = Application(
        question_bank_path=args.question_bank,
        show_correct_answers=args.show_correct_answers
    )
    app.run()


if __name__ == "__main__":
    main()
