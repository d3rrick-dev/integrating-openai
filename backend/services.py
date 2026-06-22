import httpx
from backend.config import settings

class OpenAIService:
    def __init__(self):
        self.api_key = settings.openai_api_key
        self.url = "https://api.openai.com/v1/responses"

    async def generate_response(self, user_text: str) -> str:
        if not self.api_key:
            raise ValueError("OpenAI API key is missing from server configurations.")

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "gpt-5.4-mini",
            "input": user_text,
            "store": True
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(self.url, json=payload, headers=headers, timeout=15.0)
                
                if response.status_code == 401:
                    raise Exception("Invalid OpenAI API key provided.")
                elif response.status_code == 429:
                    raise Exception("OpenAI API rate limit exceeded. Please try again later.")
                elif response.status_code != 200:
                    raise Exception(f"OpenAI API returned an unexpected error status: {response.status_code}")
                
                response_data = response.json()
                
                try:
                    outputs = response_data.get("output", [])
                    if outputs:
                        contents = outputs[0].get("content", [])
                        if contents:
                            extracted_text = contents[0].get("text", "")
                            if extracted_text:
                                return extracted_text.strip()
                    
                    raise ValueError("OpenAI response structure was valid JSON but lacked text output.")
                    
                except (KeyError, IndexError, AttributeError) as parse_err:
                    raise Exception(f"Failed to parse OpenAI nested response structure: {str(parse_err)}")

            except httpx.TimeoutException:
                raise Exception("The request to OpenAI API timed out.")
            except httpx.RequestError as e:
                raise Exception(f"Network error while communicating with OpenAI: {str(e)}")