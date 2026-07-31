from ollama import chat


def ask_gemma(prompt: str):

    try:

        response = chat(
            model="gemma3:4b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0
            }
        )

        return response["message"]["content"]

    except Exception as e:

        print("\nOLLAMA ERROR:")
        print(e)

        return ""