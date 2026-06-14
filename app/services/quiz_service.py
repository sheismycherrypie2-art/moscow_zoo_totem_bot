from app.data.animals import ANIMALS
from app.data.quiz import QUESTIONS


def empty_scores() -> dict[str, int]:
    return {animal_id: 0 for animal_id in ANIMALS}


def add_answer_scores(scores: dict[str, int], question_index: int, answer_index: int) -> dict[str, int]:
    answer = QUESTIONS[question_index]["answers"][answer_index]
    new_scores = dict(scores)
    for animal_id, value in answer["scores"].items():
        new_scores[animal_id] = new_scores.get(animal_id, 0) + value
    return new_scores


def get_winner(scores: dict[str, int]) -> str:
    # При равенстве побеждает тот, кто раньше указан в ANIMALS.
    return max(ANIMALS.keys(), key=lambda animal_id: (scores.get(animal_id, 0), -list(ANIMALS).index(animal_id)))


def progress_text(question_index: int) -> str:
    return f"Вопрос {question_index + 1} из {len(QUESTIONS)}"
