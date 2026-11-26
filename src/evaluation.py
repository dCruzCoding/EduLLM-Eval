import json
from pathlib import Path

from src.llm_client import GeminiClient
from src.experiment_logger import ExperimentLogger


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_PATH = PROJECT_ROOT / "data" / "evaluation_dataset.json"
RUBRIC_PATH = PROJECT_ROOT / "config" / "scoring_rubric.json"
PROMPT_A_PATH = PROJECT_ROOT / "prompts" / "prompt_a.txt"
PROMPT_B_PATH = PROJECT_ROOT / "prompts" / "prompt_b.txt"


def load_json(path: str | Path) -> dict:
    """Load a JSON configuration or dataset file."""

    path = Path(path)

    if not path.is_absolute():
        path = PROJECT_ROOT / path

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def load_rubric_text() -> str:
    """Convert the scoring rubric JSON into readable prompt text."""

    rubric = load_json(RUBRIC_PATH)

    lines = [
        f"Rubric: {rubric['rubric_name']}",
        f"Version: {rubric['version']}",
        "",
        "Score criteria:"
    ]

    for score, criterion in rubric["criteria"].items():
        lines.append(
            f"{score} - {criterion['label']}: "
            f"{criterion['description']}"
        )

    lines.append("")
    lines.append("Additional evaluation notes:")

    for note in rubric.get("annotation_notes", []):
        lines.append(f"- {note}")

    return "\n".join(lines)


def load_prompt_template(condition: str) -> str:
    """Load the prompt associated with an experimental condition."""

    prompt_paths = {
        "A": PROMPT_A_PATH,
        "B": PROMPT_B_PATH
    }

    if condition not in prompt_paths:
        raise ValueError("Condition must be either 'A' or 'B'.")

    with prompt_paths[condition].open("r", encoding="utf-8") as file:
        return file.read()


def build_prompt(item: dict, condition: str) -> str:
    """Build the final prompt for a dataset item."""

    template = load_prompt_template(condition)

    prompt_data = {
        "problem": item["problem"],
        "student_response": item["student_response"]
    }

    if condition == "B":
        prompt_data["rubric_text"] = load_rubric_text()

    return template.format(**prompt_data)


def evaluate_item(
    client: GeminiClient,
    item: dict,
    condition: str,
    run_number: int = 1,
    logger: ExperimentLogger | None = None
) -> dict:
    """Evaluate one student response and optionally save the result."""

    prompt = build_prompt(item, condition)

    result = client.generate_structured(prompt)

    # Validate the model output
    required_fields = {"score", "reasoning", "strengths", "errors"}

    if not required_fields.issubset(result.keys()):
        raise ValueError("The model response is missing required fields.")

    if type(result["score"]) is not int or not 0 <= result["score"] <= 3:
        raise ValueError("Invalid evaluation score.")

    if not isinstance(result["reasoning"], str):
        raise ValueError("The reasoning field must be a string.")

    if not isinstance(result["strengths"], list):
        raise ValueError("The strengths field must be a list.")

    if not isinstance(result["errors"], list):
        raise ValueError("The errors field must be a list.")

    evaluation_result = {
        "item_id": item["id"],
        "condition": condition,
        "run_number": run_number,
        "reference_score": item["reference_score"],
        "model_score": result["score"],
        "reasoning": result["reasoning"],
        "strengths": result["strengths"],
        "errors": result["errors"]
    }

    # Save the result if a logger was provided
    if logger is not None:
        logger.log_result(evaluation_result)

    return evaluation_result

