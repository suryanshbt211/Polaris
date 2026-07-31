import re

def extract_score(text):

    match = re.search(
        r'(\d+(?:\.\d+)?)\s*/\s*10',
        text
    )

    if not match:
        return 0

    score = float(match.group(1))

    return max(
        0,
        min(score, 10)
    )