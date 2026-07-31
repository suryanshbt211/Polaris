from workflows.evaluation_graph import evaluation_graph

import time


state = {
    "question": "Explain backpropagation",
    "answer": """
Backpropagation computes gradients using chain rule.
Gradient descent updates weights.
Loss is minimized over iterations.
""",
    "rubric": """
{
 "correctness":40,
 "completeness":30,
 "understanding":20,
 "examples":10
}
""",
    "course_code": "CS601"
}


start = time.time()

for i in range(50):

    result = evaluation_graph.invoke(
        state
    )

    print(
        f"Run {i+1} | Score={result['weighted_score']}"
    )

end = time.time()

print("\nTotal Time:", end - start)