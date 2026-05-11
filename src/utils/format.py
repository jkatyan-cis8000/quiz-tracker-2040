from src.types.quiz import Answer, Question, Score


def format_score(score: Score) -> str:
    """Display score summary."""
    return f"Score: {score.correct_count}/{score.question_count} correct. Total: {score.total_points} points."


def format_question(question: Question, index: int) -> str:
    """Display question with options."""
    lines = [f"\nQuestion {index + 1}: {question.text}"]
    if question.options:
        for i, option in enumerate(question.options):
            lines.append(f"  {i + 1}. {option}")
    return "\n".join(lines)


def format_answer_result(question: Question, answer: Answer) -> str:
    """Display answer feedback."""
    correct = "✓" if answer.is_correct else "✗"
    feedback = [f"{correct} {question.text}"]
    feedback.append(f"  Your answer: {answer.user_answer}")
    if not answer.is_correct:
        feedback.append(f"  Correct answer: {question.correct_answer}")
    if answer.points_earned > 0:
        feedback.append(f"  Points earned: {answer.points_earned}/{question.points}")
    return "\n".join(feedback)
