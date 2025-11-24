import logging
from collections.abc import Generator
from typing import Optional, Union

import requests

from dify_plugin import LargeLanguageModel
from dify_plugin.entities import I18nObject
from dify_plugin.entities.model import (
    AIModelEntity,
    FetchFrom,
    ModelType,
)
from dify_plugin.entities.model.llm import (
    LLMResult,
    LLMResultChunk,
    LLMUsage,
)
from dify_plugin.entities.model.message import (
    PromptMessage,
    PromptMessageTool,
    UserPromptMessage,
    AssistantPromptMessage,
    SystemPromptMessage,
)
from dify_plugin.errors.model import (
    CredentialsValidateFailedError,
    InvokeAuthorizationError,
    InvokeBadRequestError,
    InvokeConnectionError,
    InvokeError,
    InvokeRateLimitError,
    InvokeServerUnavailableError,
)

from utils.api_client import api_request

logger = logging.getLogger(__name__)


class ContextualAiLargeLanguageModel(LargeLanguageModel):
    """
    Model class for Contextual AI Grounded Language Model (GLM).
    """

    def _invoke(
        self,
        model: str,
        credentials: dict,
        prompt_messages: list[PromptMessage],
        model_parameters: dict,
        tools: Optional[list[PromptMessageTool]] = None,
        stop: Optional[list[str]] = None,
        stream: bool = True,
        user: Optional[str] = None,
    ) -> Union[LLMResult, Generator]:
        """
        Invoke large language model

        :param model: model name
        :param credentials: model credentials
        :param prompt_messages: prompt messages
        :param model_parameters: model parameters
        :param tools: tools for tool calling (not supported by GLM)
        :param stop: stop words (not supported by GLM)
        :param stream: is stream response (GLM doesn't support streaming)
        :param user: unique user id
        :return: full response or stream response chunk generator result
        """
        api_key = credentials.get("api_key")
        if not api_key:
            raise InvokeAuthorizationError("API key is required")
        
        knowledge_str = model_parameters.get("knowledge", "")
        
        # Parse knowledge sources (comma-separated)
        knowledge = [k.strip() for k in knowledge_str.split(",") if k.strip()] if knowledge_str else []
        
        # Convert prompt messages to API format
        messages = []
        system_prompt = None
        
        for msg in prompt_messages:
            if isinstance(msg, SystemPromptMessage):
                # Extract system prompt
                system_prompt = msg.content if isinstance(msg.content, str) else str(msg.content)
            elif isinstance(msg, UserPromptMessage):
                content = msg.content if isinstance(msg.content, str) else str(msg.content)
                messages.append({"role": "user", "content": content})
            elif isinstance(msg, AssistantPromptMessage):
                content = msg.content if isinstance(msg.content, str) else str(msg.content)
                messages.append({"role": "assistant", "content": content})
            else:
                # Fallback for other message types
                content = str(msg.content) if hasattr(msg, 'content') else str(msg)
                messages.append({"role": "user", "content": content})
        
        if not messages:
            raise InvokeBadRequestError("At least one message is required")
        
        # Ensure last message is from user (API requirement)
        if messages[-1].get("role") != "user":
            raise InvokeBadRequestError("The last message must be from the user")
        
        if not model:
            raise InvokeBadRequestError("Model is required")
        
        if model not in ("v1", "v2"):
            raise InvokeBadRequestError(f"Invalid model: {model}. Supported models: v1, v2")
        
        body = {
            "model": model,
            "messages": messages,
            "knowledge": knowledge,
        }
        
        # Add system prompt if available
        if system_prompt:
            body["system_prompt"] = system_prompt
        
        # Add model parameters
        if "temperature" in model_parameters:
            body["temperature"] = float(model_parameters["temperature"])
        else:
            body["temperature"] = 0.0
        
        if "top_p" in model_parameters:
            body["top_p"] = float(model_parameters["top_p"])
        else:
            body["top_p"] = 0.9
        
        if "max_tokens" in model_parameters:
            body["max_new_tokens"] = int(model_parameters["max_tokens"])
        else:
            body["max_new_tokens"] = 1024
        
        # Add avoid_commentary if specified
        if "avoid_commentary" in model_parameters:
            body["avoid_commentary"] = bool(model_parameters["avoid_commentary"])
        else:
            body["avoid_commentary"] = False
        
        try:
            resp = api_request(
                method="POST",
                uri="/v1/generate",
                api_key=api_key,
                body=body
            )
            
            response_text = resp.get("response", "")
            
            result = LLMResult(
                model=model,
                prompt_messages=prompt_messages,
                message=AssistantPromptMessage(content=response_text),
                usage=LLMUsage(
                    prompt_tokens=0,
                    completion_tokens=0,
                    total_tokens=0,
                    prompt_unit_price=0.0,
                    prompt_price_unit=0.0,
                    prompt_price=0.0,
                    completion_unit_price=0.0,
                    completion_price_unit=0.0,
                    completion_price=0.0,
                    total_price=0.0,
                    currency="USD",
                    latency=0.0,
                ),
            )
            
            if stream:
                def _generate() -> Generator[LLMResultChunk, None, None]:
                    yield LLMResultChunk(
                        model=model,
                        prompt_messages=prompt_messages,
                        delta={
                            "index": 0,
                            "message": AssistantPromptMessage(content=response_text)
                        },
                        usage=LLMUsage(
                            prompt_tokens=0,
                            completion_tokens=0,
                            total_tokens=0,
                            prompt_unit_price=0.0,
                            prompt_price_unit=0.0,
                            prompt_price=0.0,
                            completion_unit_price=0.0,
                            completion_price_unit=0.0,
                            completion_price=0.0,
                            total_price=0.0,
                            currency="USD",
                            latency=0.0,
                        ),
                        finish_reason="stop",
                    )
                return _generate()
            else:
                return result
            
        except requests.exceptions.ConnectionError as e:
            raise InvokeConnectionError(str(e))
        except requests.exceptions.HTTPError as e:
            if e.response.status_code in (401, 403):
                raise InvokeAuthorizationError(str(e))
            elif e.response.status_code == 429:
                raise InvokeRateLimitError(str(e))
            elif e.response.status_code >= 500:
                raise InvokeServerUnavailableError(str(e))
            else:
                raise InvokeBadRequestError(str(e))
        except InvokeError as e:
            raise e
        except Exception as e:
            error_msg = str(e)
            if "401" in error_msg or "403" in error_msg:
                raise InvokeAuthorizationError(error_msg)
            elif "429" in error_msg:
                raise InvokeRateLimitError(error_msg)
            elif "500" in error_msg or "502" in error_msg or "503" in error_msg:
                raise InvokeServerUnavailableError(error_msg)
            else:
                raise InvokeError(error_msg)
   
    def get_num_tokens(
        self,
        model: str,
        credentials: dict,
        prompt_messages: list[PromptMessage],
        tools: Optional[list[PromptMessageTool]] = None,
    ) -> int:
        """
        Get number of tokens for given prompt messages.
        Uses a simple estimation: ~4 characters per token.

        :param model: model name
        :param credentials: model credentials
        :param prompt_messages: prompt messages
        :param tools: tools for tool calling
        :return: estimated token count
        """
        total_chars = 0
        for msg in prompt_messages:
            if hasattr(msg, 'content'):
                content = msg.content if isinstance(msg.content, str) else str(msg.content)
                total_chars += len(content)
        
        # Simple estimation: ~4 characters per token
        estimated_tokens = total_chars // 4
        return max(estimated_tokens, 1)

    def validate_credentials(self, model: str, credentials: dict) -> None:
        """
        Validate model credentials by making a test API call.

        :param model: model name
        :param credentials: model credentials
        :return:
        """
        api_key = credentials.get("api_key")
        if not api_key:
            raise CredentialsValidateFailedError("API key is required")
        
        try:
            test_model = model or "v1"
            if test_model not in ("v1", "v2"):
                raise CredentialsValidateFailedError(f"Invalid model: {test_model}. Supported models: v1, v2")
            
            body = {
                "model": test_model,
                "messages": [{"role": "user", "content": "test"}],
                "knowledge": ["test-knowledge-source"],
                "max_new_tokens": 10,
            }
            
            api_request(
                method="POST",
                uri="/v1/generate",
                api_key=api_key,
                body=body
            )
        except Exception as ex:
            raise CredentialsValidateFailedError(str(ex))

    @property
    def _invoke_error_mapping(self) -> dict[type[InvokeError], list[type[Exception]]]:
        return {
            InvokeConnectionError: [requests.exceptions.ConnectionError],
            InvokeServerUnavailableError: [requests.exceptions.HTTPError],
            InvokeRateLimitError: [],
            InvokeAuthorizationError: [requests.exceptions.HTTPError],
            InvokeBadRequestError: [requests.exceptions.RequestException],
        }

    def get_customizable_model_schema(
        self, model: str, credentials: dict
    ) -> AIModelEntity:
        """
        Generate custom model entities from credentials.

        :param model: model name
        :param credentials: credentials

        :return: model schema
        """
        entity = AIModelEntity(
            model=model,
            label=I18nObject(
                en_US=f"Contextual AI GLM {model}",
                zh_Hans=f"Contextual AI GLM {model}",
                ja_JP=f"Contextual AI GLM {model}",
                pt_BR=f"Contextual AI GLM {model}",
            ),
            model_type=ModelType.LLM,
            features=[],
            fetch_from=FetchFrom.CUSTOMIZABLE_MODEL,
            model_properties={
                "mode": "chat",
                "context_size": 32000,
            },
            parameter_rules=[],
        )

        return entity
