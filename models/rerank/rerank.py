from typing import Optional, List

import requests

from dify_plugin import RerankModel
from dify_plugin.entities import I18nObject
from dify_plugin.entities.model import AIModelEntity, FetchFrom, ModelPropertyKey, ModelType
from dify_plugin.errors.model import (
    CredentialsValidateFailedError,
    InvokeAuthorizationError,
    InvokeBadRequestError,
    InvokeConnectionError,
    InvokeError,
    InvokeRateLimitError,
    InvokeServerUnavailableError,
)
from dify_plugin.entities.model.rerank import (
    RerankDocument,
    RerankResult,
)

from utils.api_client import api_request


class ContextualAiRerankModel(RerankModel):
    """
    Model class for ContextualAi rerank model.
    """

    def _invoke(
        self,
        model: str,
        credentials: dict,
        query: str,
        docs: list[str],
        score_threshold: Optional[float] = None,
        top_n: Optional[int] = None,
        user: Optional[str] = None,
        **kwargs,
    ) -> RerankResult:
        """
        Invoke rerank model

        :param model: model name
        :param credentials: model credentials
        :param query: search query
        :param docs: docs for reranking
        :param score_threshold: score threshold
        :param top_n: top n documents to return
        :param user: unique user id
        :return: rerank result
        """
        api_key = credentials.get("api_key")
        if not api_key:
            raise InvokeAuthorizationError("API key is required")
        
        if not query:
            raise InvokeBadRequestError("Query is required")
        
        if not docs or len(docs) == 0:
            raise InvokeBadRequestError("At least one document is required")
        
        if not model:
            raise InvokeBadRequestError("Model is required")
        
        instruction = kwargs.get("instruction", "")
        
        body = {
            "query": query,
            "documents": docs,
            "model": model
        }
        
        if instruction:
            body["instruction"] = instruction
        
        if top_n and top_n > 0:
            body["top_n"] = top_n
        
        try:
            resp = api_request(
                method="POST",
                uri="/v1/rerank",
                api_key=api_key,
                body=body
            )
            
            results = resp.get("results", [])
            if not isinstance(results, list):
                results = []
            
            rerank_documents: List[RerankDocument] = []
            
            for result in results:
                if not isinstance(result, dict):
                    continue
                    
                index = result.get("index", -1)
                relevance_score = result.get("relevance_score", 0.0)
                
                if index < 0 or index >= len(docs):
                    continue
                
                if score_threshold is not None and relevance_score < score_threshold:
                    continue
                
                rerank_documents.append(RerankDocument(
                    index=index,
                    text=docs[index],
                    score=relevance_score,
                ))
            
            if top_n and top_n > 0:
                rerank_documents = rerank_documents[:top_n]
            
            return RerankResult(
                model=model,
                docs=rerank_documents,
            )
            
        except Exception as e:
            error_msg = str(e)
            if isinstance(e, requests.exceptions.ConnectionError) or isinstance(e, requests.exceptions.Timeout):
                raise InvokeConnectionError(error_msg)
            elif isinstance(e, requests.exceptions.HTTPError):
                if hasattr(e, 'response') and e.response is not None:
                    status_code = e.response.status_code
                    if status_code in (401, 403):
                        raise InvokeAuthorizationError(error_msg)
                    elif status_code == 429:
                        raise InvokeRateLimitError(error_msg)
                    elif status_code >= 500:
                        raise InvokeServerUnavailableError(error_msg)
                    else:
                        raise InvokeBadRequestError(error_msg)
                else:
                    raise InvokeBadRequestError(error_msg)
            elif isinstance(e, InvokeError):
                raise e
            else:
                if "401" in error_msg or "403" in error_msg or "Invalid API key" in error_msg or "authorization" in error_msg.lower():
                    raise InvokeAuthorizationError(error_msg)
                elif "429" in error_msg or "rate limit" in error_msg.lower():
                    raise InvokeRateLimitError(error_msg)
                elif "500" in error_msg or "502" in error_msg or "503" in error_msg or "504" in error_msg or "server" in error_msg.lower():
                    raise InvokeServerUnavailableError(error_msg)
                elif "connection" in error_msg.lower() or "timeout" in error_msg.lower():
                    raise InvokeConnectionError(error_msg)
                else:
                    raise InvokeBadRequestError(error_msg)

    def validate_credentials(self, model: str, credentials: dict) -> None:
        """
        Validate model credentials

        :param model: model name
        :param credentials: model credentials
        :return:
        """
        try:
            if not model:
                raise CredentialsValidateFailedError("Model is required")
            self._invoke(
                model=model,
                credentials=credentials,
                query="What is the capital of the United States?",
                docs=[
                    "Carson City is the capital city of the American state of Nevada. At the 2010 United States "
                    "Census, Carson City had a population of 55,274.",
                    "The Commonwealth of the Northern Mariana Islands is a group of islands in the Pacific Ocean that "
                    "are a political division controlled by the United States. Its capital is Saipan.",
                ],
                score_threshold=0.8,
            )
        except Exception as ex:
            raise CredentialsValidateFailedError(str(ex))

    @property
    def _invoke_error_mapping(self) -> dict[type[InvokeError], list[type[Exception]]]:
        return {
            InvokeConnectionError: [requests.exceptions.ConnectionError, requests.exceptions.Timeout],
            InvokeServerUnavailableError: [requests.exceptions.HTTPError],
            InvokeRateLimitError: [],
            InvokeAuthorizationError: [requests.exceptions.HTTPError],
            InvokeBadRequestError: [requests.exceptions.RequestException],
        }

    def get_customizable_model_schema(
        self, model: str, credentials: dict
    ) -> AIModelEntity:
        """
        generate custom model entities from credentials
        """
        entity = AIModelEntity(
            model=model,
            label=I18nObject(en_US=model),
            model_type=ModelType.RERANK,
            fetch_from=FetchFrom.CUSTOMIZABLE_MODEL,
            model_properties={
                ModelPropertyKey.CONTEXT_SIZE: int(credentials.get("context_size") or 8192)
            },
        )

        return entity
