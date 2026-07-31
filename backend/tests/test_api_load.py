import requests

for i in range(20):

    r = requests.post(
        "http://127.0.0.1:8000/evaluate",
        json={
            "question": "Explain backpropagation",
            "answer": "Backpropagation computes gradients using chain rule.",
            "rubric": "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",
            "course_code": "CS601"
        }
    )

    print(i + 1, r.status_code)