import json
import re


def extract_json(text: str) -> dict:
    """
    Extract a JSON object from an LLM response.
    Handles markdown code fences like ```json ... ```
    """

    # Remove leading/trailing whitespace
    text = text.strip()

    # Remove ```json
    text = re.sub(r"^```json\s*", "", text, flags=re.IGNORECASE)

    # Remove ```
    text = re.sub(r"```$", "", text.strip())

    text = text.strip()

    return json.loads(text)