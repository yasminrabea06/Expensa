import httpx

from PIL import Image
from google import genai
from google.genai import types, errors
from pydantic import ValidationError

from src.core.config import settings
from src.core.errors import (
    LLMConfigurationError,
    LLMRateLimitError,
    LLMTemporaryError,
    LLMResponseError,
)
from src.integrations.llm.prompts import EXPENSE_EXTRACTION_SYSTEM_PROMPT
from src.models.extraction import ExpenseExtractionResult


def extract_expenses(
    text: str | None = None,
    image: Image.Image | None = None,
) -> ExpenseExtractionResult:
    """Extract expenses from technician text and/or receipt image."""

    if not text and image is None:
        raise ValueError("Text or receipt image is required.")

    if not settings.GEMINI_API_KEY:
        raise LLMConfigurationError("Gemini API key is missing.")

    client = genai.Client(
        api_key=settings.GEMINI_API_KEY,
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(
                attempts=3,
                initial_delay=1.0,
                max_delay=4.0,
                http_status_codes=[408, 429, 500, 502, 503, 504, 529],
            )
        ),
    )

    contents = []

    if text:
        contents.append(f"Technician submission:\n{text}")

    if image is not None:
        contents.append(image)

    try:
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=EXPENSE_EXTRACTION_SYSTEM_PROMPT,
                response_mime_type="application/json",
                response_schema=ExpenseExtractionResult,
            ),
        )

        if response.parsed is not None:
            return ExpenseExtractionResult.model_validate(response.parsed)

        if response.text:
            return ExpenseExtractionResult.model_validate_json(response.text)

        raise LLMResponseError("Gemini returned an empty response.")

    except errors.APIError as error:
        status_code = error.code

        if status_code == 429:
            raise LLMRateLimitError(
                "Gemini API rate limit exceeded."
            ) from error

        if status_code in (401, 403, 404):
            raise LLMConfigurationError(
                "Gemini authentication or model configuration failed."
            ) from error

        if status_code in (408, 500, 502, 503, 504, 529):
            raise LLMTemporaryError(
                "Gemini service is temporarily unavailable."
            ) from error

        raise LLMResponseError(
            f"Gemini API request failed with status {status_code}."
        ) from error

    except (httpx.TimeoutException, httpx.NetworkError) as error:
        raise LLMTemporaryError(
            "A network error occurred while contacting Gemini."
        ) from error

    except ValidationError as error:
        raise LLMResponseError(
            "Gemini returned data that does not match the expected schema."
        ) from error