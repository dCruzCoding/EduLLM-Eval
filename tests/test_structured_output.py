
from src.llm_client import GeminiClient


def main():
    prompt = """
    Evaluate this fictional student response to a mathematics problem.

    Problem:
    A box contains 4 bags with 3 apples in each bag.
    How many apples are there in total?

    Student response:
    "I need to multiply 4 by 3. The result is 12."

    Evaluation scale:
    0 = No demonstrated understanding.
    1 = Very limited understanding.
    2 = Partial understanding.
    3 = Correct and complete reasoning.

    Evaluate the mathematical reasoning.
    """

    print("Testing structured evaluation output...")

    with GeminiClient() as client:
        result = client.generate_structured(prompt)

        print("\nEvaluation result:")
        print(result)

        print("\nReturned data type:", type(result))

    print("\nStructured output test completed.")


if __name__ == "__main__":
    main()
