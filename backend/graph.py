from workflows.evaluation_graph import evaluation_graph


state = {

    "question": "Explain backpropagation",

    "answer": """
    Backpropagation computes gradients using the chain rule.
    These gradients are propagated backward through the network
    and used by gradient descent to update weights and biases.
    This process minimizes error and improves model accuracy.
    """,

    "rubric": """
    Correctness: 40%
    Completeness: 30%
    Understanding: 20%
    Examples: 10%
    """,

    "course_code": "CS601",

    "syllabus": """
    Unit 1: Neural Networks

    Topics:
    - Perceptron
    - Forward Propagation
    - Backpropagation
    - Gradient Descent
    """,

    "model_answer": """
    Backpropagation is a training algorithm for neural networks.
    During forward propagation predictions are generated.
    The loss function computes error.
    Using the chain rule, gradients are calculated for every weight.
    Gradient descent updates weights and biases to minimize loss.
    """
}

result = evaluation_graph.invoke(
    state
)

print("\n====================")
print("POLARIS RESULT")
print("====================\n")

print(result)