from agents.reference import build_reference_knowledge

result = build_reference_knowledge(
    question="Explain backpropagation in neural networks.",
    rubric="Correctness 40%, Completeness 30%, Understanding 20%, Examples 10%",
    syllabus="""
    Unit 1: Neural Networks

    Topics:
    - Perceptron
    - Forward Propagation
    - Backpropagation
    """,
    course_outcomes="""
    CO1: Understand neural network architectures
    CO2: Implement training algorithms
    CO3: Analyze model performance
    """
)

print(result)