from src.evaluation import load_json, evaluate_item
from src.llm_client import GeminiClient
from src.experiment_logger import ExperimentLogger


def run_experiment(
    max_items=None,
    runs_per_condition=3,
    reset_results=False
):
    """Run or resume the evaluation experiment."""

    print("Starting EduLLM-Eval experiment...")

    dataset = load_json("data/evaluation_dataset.json")
    items = dataset["items"]

    if max_items is not None:
        items = items[:max_items]

    conditions = ["A", "B"]

    total_evaluations = (
        len(items) * len(conditions) * runs_per_condition
    )

    print(f"\nItems: {len(items)}")
    print(f"Conditions: {len(conditions)}")
    print(f"Runs per condition: {runs_per_condition}")
    print(f"Total evaluations: {total_evaluations}")

    logger = ExperimentLogger(reset=reset_results)

    # Identify previously completed evaluations
    completed_keys = logger.get_completed_evaluations()
    completed = len(completed_keys)

    print(f"\nPreviously completed: {completed}")
    print(f"Remaining evaluations: {total_evaluations - completed}")

    with GeminiClient() as client:

        for item in items:

            print(f"\nProcessing item {item['id']}...")

            for condition in conditions:

                for run_number in range(1, runs_per_condition + 1):

                    key = (item["id"], condition, run_number)

                    # Skip evaluations already saved
                    if key in completed_keys:
                        print(
                            f"  Condition {condition} | "
                            f"Run {run_number} | Already completed"
                        )
                        continue

                    print(
                        f"  Condition {condition} | "
                        f"Run {run_number}"
                    )

                    result = evaluate_item(
                        client=client,
                        item=item,
                        condition=condition,
                        run_number=run_number,
                        logger=logger
                    )

                    completed_keys.add(key)
                    completed += 1

                    print(
                        f"    Reference: {result['reference_score']} | "
                        f"Gemini: {result['model_score']}"
                    )

                    print(
                        f"    Progress: {completed}/{total_evaluations}"
                    )

    print("\nExperiment completed successfully.")
    print(f"Evaluations saved: {completed}")

    return completed


if __name__ == "__main__":
    run_experiment(
        runs_per_condition=3,
        reset_results=False
    )
