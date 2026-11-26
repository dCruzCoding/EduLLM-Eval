from src.experiment_logger import ExperimentLogger
from src.evaluation import load_json, build_prompt, evaluate_item
from src.llm_client import GeminiClient


def main():
    print("Testing EduLLM-Eval evaluation module...")

    dataset = load_json(
        "data/evaluation_dataset.json"
    )

    item = dataset["items"][0]

    # Check prompt construction
    prompt_a = build_prompt(item, "A")
    prompt_b = build_prompt(item, "B")

    print("\nPrompt A generated:", len(prompt_a), "characters")
    print("Prompt B generated:", len(prompt_b), "characters")

    # Run one real evaluation
    print("\nRunning one evaluation with Gemini...")
        
    logger = ExperimentLogger()

    with GeminiClient() as client:
        result = evaluate_item(
            client=client,
            item=item,
            condition="A",
            run_number=1,
            logger=logger
        )

    print("\nEvaluation result:")
    print(result)

    print("\nEvaluation module test completed.")


if __name__ == "__main__":
    main()
