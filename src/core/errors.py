class LLMError(Exception):
    """Base exception for LLM-related errors."""


class LLMConfigurationError(LLMError):
    """Raised when the LLM configuration is invalid."""


class LLMRateLimitError(LLMError):
    """Raised when the API rate limit is exceeded."""


class LLMTemporaryError(LLMError):
    """Raised when a temporary API or network error occurs."""


class LLMResponseError(LLMError):
    """Raised when the LLM returns an invalid or unusable response."""