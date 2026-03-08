import requests
from bs4 import BeautifulSoup
from typing import Optional

def fetch_and_extract_text(url: str) -> Optional[str]:
    """Fetch the URL and extract visible text content.
    Returns None if the request fails or content cannot be parsed.
    """
    try:
        response = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0 (compatible; BMadBot/1.0)"})
        response.raise_for_status()
    except Exception as e:
        # Log could be added here
        return None
    soup = BeautifulSoup(response.text, "html.parser")
    # Remove script/style elements
    for element in soup(["script", "style", "noscript"]):
        element.decompose()
    # Get text and clean up whitespace
    text = soup.get_text(separator=" ", strip=True)
    return text if text else None
