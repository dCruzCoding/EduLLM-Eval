
from src.llm_client import GeminiClient


def main():
    print("Testing EduLLM-Eval GeminiClient...")

    with GeminiClient() as client:
        response = client.generate_text(
            prompt=(
                "Reply with exactly: "
                "EduLLM-Eval client working correctly."
            )
        )

        print("\nGemini response:")
        print(response)

    print("\nConnection test completed successfully.")


if __name__ == "__main__":
    main()
