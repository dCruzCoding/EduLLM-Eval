
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load evaluation schema from JSON configuration
PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = PROJECT_ROOT / "config" / "evaluation_schema.json"

with SCHEMA_PATH.open("r", encoding="utf-8") as file:
    EVALUATION_SCHEMA = json.load(file)


class GeminiClient:
    """Client for interacting with the Gemini API."""

    def __init__(self):
        load_dotenv(PROJECT_ROOT / ".env")

        api_key = os.getenv("GEMINI_API_KEY")
        self.model = os.getenv("GEMINI_MODEL")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found.")

        if not self.model:
            raise ValueError("GEMINI_MODEL not found.")

        self._client = genai.Client(api_key=api_key)

    def generate_text(
        self,
        prompt: str,
        temperature: float = 0.0,
        max_output_tokens: int = 512
    ) -> str:
        """Generate a standard text response."""

        if not prompt or not prompt.strip():
            raise ValueError("The prompt cannot be empty.")

        response = self._client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=temperature,
                max_output_tokens=max_output_tokens
            )
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text.strip()

    def generate_structured(
        self,
        prompt: str,
        temperature: float = 0.0,
        max_output_tokens: int = 512
    ) -> dict:
        """Generate a structured evaluation response."""

        if not prompt or not prompt.strip():
            raise ValueError("The prompt cannot be empty.")

        response = self._client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=temperature,
                max_output_tokens=max_output_tokens,
                response_mime_type="application/json",
                response_json_schema=EVALUATION_SCHEMA
            )
        )

        if response.parsed is None:
            raise RuntimeError(
                "Gemini did not return a valid structured response."
            )

        result = response.parsed

        if not 0 <= result["score"] <= 3:
            raise ValueError("The returned score must be between 0 and 3.")

        return result

    def close(self):
        """Close the API client connection."""
        self._client.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()
