import requests

def generate_explanation(query: str) -> str:
    """
    Generate educational explanation using Pollinations free text API.
    """

    try:
        url = f"https://text.pollinations.ai/{query}"
        response = requests.get(url, timeout=15)

        if response.status_code == 200 and response.text.strip():
            return response.text
        else:
            return "Unable to generate explanation at the moment."

    except Exception as e:
        return "Error generating explanation."
