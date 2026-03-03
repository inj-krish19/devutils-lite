import re
from typing import List, Any


def slugify(text: str) -> str:
    """
    Convert a string into a URL-friendly slug.
    """
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_-]+", "-", text)
    text = re.sub(r"^-+|-+$", "", text)
    return text


def chunk_list(data: List[Any], size: int) -> List[List[Any]]:
    """
    Split a list into chunks of given size.
    """
    if size <= 0:
        raise ValueError("Chunk size must be greater than 0")

    return [data[i:i + size] for i in range(0, len(data), size)]