import requests
from typing import Dict, Any, Optional


def api_request(
    method: str,
    uri: str,
    api_key: str,
    qs: Optional[Dict[str, Any]] = None,
    body: Optional[Dict[str, Any]] = None,
    json: bool = True,
    headers: Optional[Dict[str, str]] = None,
    form_data: Optional[Dict[str, Any]] = None,
    timeout: int = 30
) -> Dict[str, Any]:
    """
    Make an HTTP request to the Contextual AI API.
    
    Args:
        method: HTTP method (GET, POST, DELETE, etc.)
        uri: API endpoint URI (e.g., '/v1/agents')
        api_key: Contextual AI API key
        qs: Query string parameters
        body: Request body for JSON requests
        json: Whether to send JSON content-type
        headers: Additional headers
        form_data: Form data for multipart requests
        timeout: Request timeout in seconds
        
    Returns:
        JSON response as dictionary
        
    Raises:
        Exception: If the API request fails
    """
    endpoint = f"https://api.contextual.ai{uri}"
    
    request_headers = {
        "Authorization": f"Bearer {api_key}",
        "accept": "application/json",
    }
    
    if json and not form_data:
        request_headers["content-type"] = "application/json"
    
    if headers:
        request_headers.update(headers)
    
    request_options: Dict[str, Any] = {
        "method": method,
        "url": endpoint,
        "headers": request_headers,
        "timeout": timeout,
    }
    
    if qs:
        request_options["params"] = qs
    
    if form_data:
        files = {}
        data = {}
        for key, value in form_data.items():
            if isinstance(value, tuple):
                files[key] = value
            else:
                data[key] = value
        
        if files:
            request_options["files"] = files
        if data:
            request_options["data"] = data
    elif body and method != "GET":
        request_options["json"] = body
    
    try:
        response = requests.request(**request_options)
        response.raise_for_status()
        
        if response.headers.get("content-type", "").startswith("application/json"):
            return response.json()
        else:
            try:
                return response.json()
            except ValueError:
                return {"data": response.text}
                
    except requests.exceptions.HTTPError as e:
        error_msg = f"API request failed: {e.response.status_code}"
        if e.response.text:
            try:
                error_data = e.response.json()
                if e.response.status_code == 422 and "detail" in error_data:
                    detail_list = error_data.get("detail", [])
                    if isinstance(detail_list, list) and len(detail_list) > 0:
                        error_messages = []
                        for detail_item in detail_list:
                            if isinstance(detail_item, dict):
                                loc = detail_item.get("loc", [])
                                msg = detail_item.get("msg", "")
                                if loc and msg:
                                    error_messages.append(f"{'.'.join(str(x) for x in loc)}: {msg}")
                                elif msg:
                                    error_messages.append(msg)
                        if error_messages:
                            error_msg = f"{error_msg}: {'; '.join(error_messages)}"
                        else:
                            error_msg = f"{error_msg}: {str(error_data)}"
                    else:
                        error_msg = f"{error_msg}: {str(error_data)}"
                else:
                    detail = error_data.get("detail", error_data.get("message", error_data.get("error", "")))
                    if detail:
                        if isinstance(detail, list):
                            error_msg = f"{error_msg}: {', '.join(str(d) for d in detail)}"
                        else:
                            error_msg = f"{error_msg}: {detail}"
                    else:
                        error_msg = f"{error_msg}: {str(error_data)}"
            except ValueError:
                error_msg = f"{error_msg} - {e.response.text[:200]}"
        raise Exception(error_msg)
    except requests.exceptions.RequestException as e:
        raise Exception(f"Request failed: {str(e)}")

