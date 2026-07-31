from llm import ask_gemma
from utils import extract_json


def parse_syllabus(syllabus_text):

    prompt = f"""
You are an academic syllabus parser.

Extract:

1. Units
2. Topics
3. Keywords

Syllabus:

{syllabus_text}

Return ONLY JSON.

{{
    "units":[
        {{
            "unit":"",
            "topics":[]
        }}
    ],

    "keywords":[]
}}
"""

    result = ask_gemma(prompt)

    parsed = extract_json(result)

    if parsed:
        return parsed

    return {
        "units": [],
        "keywords": []
    }