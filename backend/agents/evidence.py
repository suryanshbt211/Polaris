from llm import ask_gemma
from utils import extract_json


def extract_evidence(question_context, answer):

    prompt = f"""
Question Context:
{question_context}

Student Answer:
{answer}

Extract explicit evidence from the student's answer.

For each concept found, return the exact supporting phrase.

Return ONLY JSON.

{{
  "evidence": [
    {{
      "concept": "",
      "supporting_text": ""
    }}
  ]
}}
"""

    result = ask_gemma(prompt)

    parsed = extract_json(result)

    if parsed and "evidence" in parsed:

        parsed["evidence"] = [
            item
            for item in parsed["evidence"]
            if item.get("supporting_text", "").strip()
        ]

    if parsed is None:
        return {
            "evidence": []
        }

    return parsed