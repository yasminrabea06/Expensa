
from unittest.mock import MagicMock, patch

import httpx
import pytest
from google.genai import errors

from src.core.errors import (
    LLMConfigurationError,
    LLMRateLimitError,
    LLMTemporaryError,
    LLMResponseError,
)
from src.integrations.llm.gemini_client import extract_expenses
from src.models.extraction import ExpenseExtractionResult


@pytest.fixture
def mock_settings():
    with patch("src.integrations.llm.gemini_client.settings") as settings:
        settings.GEMINI_API_KEY = "test-api-key"
        settings.GEMINI_MODEL = "gemini-test-model"
        yield settings


@pytest.fixture
def mock_client(mock_settings):
    with patch("src.integrations.llm.gemini_client.genai.Client") as client_class:
        client = client_class.return_value
        yield client


@pytest.fixture
def valid_result():
    return ExpenseExtractionResult(
        expenses=[
            {
                "description": "Fuel",
                "amount": 250,
                "currency": "EGP",
            }
        ],
        needs_clarification=False,
        clarification_question=None,
    )


def test_extract_expenses_requires_input():
    with pytest.raises(ValueError, match="Text or receipt image is required"):
        extract_expenses()


def test_extract_expenses_requires_api_key(mock_settings):
    mock_settings.GEMINI_API_KEY = ""

    with pytest.raises(LLMConfigurationError, match="API key is missing"):
        extract_expenses(text="Fuel 250 EGP")


def test_extract_expenses_with_parsed_response(
    mock_client, valid_result
):
    mock_client.models.generate_content.return_value.parsed = valid_result

    result = extract_expenses(text="Fuel 250 EGP")

    assert result == valid_result
    mock_client.models.generate_content.assert_called_once()


def test_extract_expenses_with_json_text_response(
    mock_client, valid_result
):
    response = mock_client.models.generate_content.return_value
    response.parsed = None
    response.text = valid_result.model_dump_json()

    result = extract_expenses(text="Fuel 250 EGP")

    assert result == valid_result


def test_extract_expenses_with_empty_response(mock_client):
    response = mock_client.models.generate_content.return_value
    response.parsed = None
    response.text = None

    with pytest.raises(LLMResponseError, match="empty response"):
        extract_expenses(text="Fuel 250 EGP")


@pytest.mark.parametrize(
    ("status_code", "expected_error"),
    [
        (429, LLMRateLimitError),
        (401, LLMConfigurationError),
        (403, LLMConfigurationError),
        (404, LLMConfigurationError),
        (408, LLMTemporaryError),
        (500, LLMTemporaryError),
        (502, LLMTemporaryError),
        (503, LLMTemporaryError),
        (504, LLMTemporaryError),
        (529, LLMTemporaryError),
        (400, LLMResponseError),
    ],
)
def test_extract_expenses_maps_api_errors(
    mock_client, status_code, expected_error
):
    api_error = errors.APIError(
        code=status_code,
        response_json={"error": {"message": "Test error"}},
    )
    mock_client.models.generate_content.side_effect = api_error

    with pytest.raises(expected_error):
        extract_expenses(text="Fuel 250 EGP")


@pytest.mark.parametrize(
    "network_error",
    [
        httpx.TimeoutException("Timeout"),
        httpx.NetworkError("Network failure"),
    ],
)
def test_extract_expenses_maps_network_errors(
    mock_client, network_error
):
    mock_client.models.generate_content.side_effect = network_error

    with pytest.raises(LLMTemporaryError, match="network error"):
        extract_expenses(text="Fuel 250 EGP")


def test_extract_expenses_maps_invalid_json(mock_client):
    response = mock_client.models.generate_content.return_value
    response.parsed = None
    response.text = '{"expenses": "invalid"}'

    with pytest.raises(LLMResponseError, match="expected schema"):
        extract_expenses(text="Fuel 250 EGP")


def test_extract_expenses_sends_text_and_configuration(
    mock_client, mock_settings
):
    response = mock_client.models.generate_content.return_value
    response.parsed = ExpenseExtractionResult(
        expenses=[],
        needs_clarification=True,
        clarification_question="What is the amount?",
    )

    extract_expenses(text="Fuel expense")

    mock_client.models.generate_content.assert_called_once()
    kwargs = mock_client.models.generate_content.call_args.kwargs

    assert kwargs["model"] == mock_settings.GEMINI_MODEL
    assert kwargs["contents"] == [
        "Technician submission:\nFuel expense"
    ]
    assert kwargs["config"].response_mime_type == "application/json"
    assert kwargs["config"].response_schema == ExpenseExtractionResult
