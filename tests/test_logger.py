
from src.experiment_logger import ExperimentLogger


def main():
    print("Testing ExperimentLogger...")

    sample_result = {
        "item_id": "TEST01",
        "condition": "A",
        "run_number": 1,
        "reference_score": 3,
        "model_score": 3,
        "reasoning": "The student used the correct mathematical operation.",
        "strengths": [
            "Correct operation",
            "Correct calculation"
        ],
        "errors": []
    }

    logger = ExperimentLogger()
    logger.log_result(sample_result)

    print("\nTest result saved successfully.")
    print("Check the results folder.")


if __name__ == "__main__":
    main()
