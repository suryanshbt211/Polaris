import json
import requests


payload = {

    "question":
    "Explain backpropagation algorithm used in neural network training.",

    "answer":
    """
    Backpropagation computes gradients of the loss function
    using the chain rule.

    During forward propagation the network produces
    predictions and computes loss.

    The error is propagated backwards through the layers.

    Gradient descent uses these gradients to update
    weights and biases and reduce prediction error.
    """,

    "rubric":
    "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",

    "course_code":
    "CS601",

    "syllabus":
    "",

    "model_answer":
    ""

}


try:

    response = requests.post(
        "http://127.0.0.1:8000/evaluate",
        json=payload,
        timeout=300
    )

    print("\nSTATUS CODE")
    print("=" * 60)
    print(response.status_code)

    print("\nRESPONSE")
    print("=" * 60)

    print(
        json.dumps(
            response.json(),
            indent=4
        )
    )

except Exception as e:

    print("\nAPI ERROR")
    print("=" * 60)
    print(str(e))