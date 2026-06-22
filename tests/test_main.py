from unittest.mock import AsyncMock, MagicMock

def test_generate_success(client, mock_openai):
    mock_res = MagicMock()
    mock_res.status_code = 200
    mock_res.json.return_value = {
        "id": "resp_084748a5f5155b07006a397e91a28881a1adeb49d1b075c74d",
        "object": "response",
        "model": "gpt-5.4-mini-2026-03-17",
        "output": [
            {
                "id": "msg_084748a5f5155b07006a397e91cfc881a19011cd15719c8267",
                "type": "message",
                "status": "completed",
                "content": [
                    {
                        "type": "output_text",
                        "text": "This is a successful mock summary parsed matching real engine logs."
                    }
                ],
                "role": "assistant"
            }
        ]
    }
    
    mock_openai.return_value = mock_res

    payload = {"text": "This is sample text intended for validation testing."}
    response = client.post("/api/generate", json=payload)
    
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["success"] is True
    assert json_data["data"] == "This is a successful mock summary parsed matching real engine logs."
    assert json_data["error"] is None

def test_generate_empty_string(client):
    # Verifies input validation structures reject empty strings
    payload = {"text": ""}
    response = client.post("/api/generate", json=payload)
    assert response.status_code == 422  

def test_generate_whitespace_only(client):
    # Verifies validation layers reject blank space pads
    payload = {"text": "        "}
    response = client.post("/api/generate", json=payload)
    assert response.status_code == 422

def test_openai_api_timeout(client, mock_openai):
    # Verifies error safety boundaries during explicit system timeouts
    import httpx
    mock_openai.side_effect = httpx.TimeoutException("Connection timed out")

    payload = {"text": "Text running during a suspected connection timeout window."}
    response = client.post("/api/generate", json=payload)
    
    assert response.status_code == 502
    json_data = response.json()
    assert json_data["success"] is False
    assert "timed out" in json_data["error"].lower()

def test_openai_api_rate_limit(client, mock_openai):
    # Verifies 429 processing issues drop into appropriate bad gateway categories
    mock_response = AsyncMock()
    mock_response.status_code = 429
    mock_openai.return_value = mock_response

    payload = {"text": "Text parsing while limits are running hot."}
    response = client.post("/api/generate", json=payload)
    
    assert response.status_code == 502
    json_data = response.json()
    assert "rate limit exceeded" in json_data["error"].lower()