import csv
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

RESULTS_DIR = PROJECT_ROOT / "results"
CSV_PATH = RESULTS_DIR / "evaluation_results.csv"
JSONL_PATH = RESULTS_DIR / "raw_responses.jsonl"


class ExperimentLogger:
    """Save experimental evaluation results to CSV and JSONL."""

    def __init__(self, reset=False):
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)

        self.fields = [
            "item_id",
            "condition",
            "run_number",
            "reference_score",
            "model_score",
            "reasoning",
            "strengths",
            "errors"
        ]

        if reset:
            for path in [CSV_PATH, JSONL_PATH]:
                if path.exists():
                    path.unlink()

    def log_result(self, result: dict):
        """Append one evaluation result to the output files."""

        with JSONL_PATH.open("a", encoding="utf-8") as file:
            file.write(
                json.dumps(result, ensure_ascii=False) + "\n"
            )

        csv_result = result.copy()
        csv_result["strengths"] = json.dumps(
            result["strengths"], ensure_ascii=False
        )
        csv_result["errors"] = json.dumps(
            result["errors"], ensure_ascii=False
        )

        file_exists = CSV_PATH.exists()

        with CSV_PATH.open(
            "a",
            encoding="utf-8",
            newline=""
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=self.fields
            )

            if not file_exists:
                writer.writeheader()

            writer.writerow(csv_result)

    def get_completed_evaluations(self) -> set:
        """Return the identifiers of previously saved evaluations."""

        completed = set()

        if not JSONL_PATH.exists():
            return completed

        with JSONL_PATH.open("r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue

                result = json.loads(line)

                key = (
                    result["item_id"],
                    result["condition"],
                    result["run_number"]
                )

                completed.add(key)

        return completed