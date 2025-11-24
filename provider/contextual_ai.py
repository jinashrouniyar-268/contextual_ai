import logging
from collections.abc import Mapping

from dify_plugin import ModelProvider
from dify_plugin.entities.model import ModelType
from dify_plugin.errors.model import CredentialsValidateFailedError
import requests

logger = logging.getLogger(__name__)


class ContextualAiModelProvider(ModelProvider):
    def validate_provider_credentials(self, credentials: Mapping) -> None:
        """
        Validate provider credentials by making a test request to the Contextual AI API.

        :param credentials: provider credentials, credentials form defined in `provider_credential_schema`.
        """
        api_key = credentials.get("api_key")
        if not api_key:
            raise CredentialsValidateFailedError("API key is required")
        
        try:
            response = requests.get(
                "https://api.contextual.ai/v1/agents",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "accept": "application/json"
                },
                timeout=10
            )
            
            if response.status_code == 401:
                raise CredentialsValidateFailedError("Invalid API key. Please check your credentials.")
            elif response.status_code == 403:
                raise CredentialsValidateFailedError("API key does not have required permissions.")
            elif not response.ok:
                raise CredentialsValidateFailedError(f"API validation failed: {response.status_code}")
                
        except requests.exceptions.RequestException as e:
            logger.exception(f"{self.get_provider_schema().provider} credentials validate failed")
            raise CredentialsValidateFailedError(f"Failed to validate credentials: {str(e)}")
