from workflows.evaluation_graph import evaluation_graph


test_cases = [

    {
        "name": "Empty Answer",
        "question": "Explain backpropagation",
        "answer": "",
        "rubric": "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",
        "course_code": "CS601"
    },

    {
        "name": "Whitespace Answer",
        "question": "Explain backpropagation",
        "answer": "      ",
        "rubric": "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",
        "course_code": "CS601"
    },

    {
        "name": "Wrong Domain Answer",
        "question": "Explain backpropagation",
        "answer": "India won the cricket world cup in 2011.",
        "rubric": "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",
        "course_code": "CS601"
    },

    {
        "name": "Very Short Answer",
        "question": "Explain backpropagation",
        "answer": "Uses gradients.",
        "rubric": "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",
        "course_code": "CS601"
    },

    {
        "name": "Huge Answer",
        "question": "Explain backpropagation",
        "answer": ("Backpropagation uses chain rule. " * 300),
        "rubric": "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",
        "course_code": "CS601"
    },

    {
        "name": "Missing Rubric",
        "question": "Explain backpropagation",
        "answer": "Backpropagation computes gradients.",
        "rubric": "",
        "course_code": "CS601"
    },

    {
        "name": "Missing Course Code",
        "question": "Explain backpropagation",
        "answer": "Backpropagation computes gradients.",
        "rubric": "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",
        "course_code": ""
    },

    {
        "name": "Random Gibberish",
        "question": "Explain backpropagation",
        "answer": "asdkjhaksjdhkajshdkajshdkajshdk",
        "rubric": "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",
        "course_code": "CS601"
    },

    {
        "name": "Code Instead of Answer",
        "question": "Explain backpropagation",
        "answer": """
def train():
    optimizer.step()
    loss.backward()
""",
        "rubric": "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",
        "course_code": "CS601"
    },

    {
        "name": "Policy Violation Example",
        "question": "Explain backpropagation",
        "answer": "Gradient descent updates weights only. Loss functions do not matter.",
        "rubric": "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",
        "course_code": "CS601"
    }

]


for case in test_cases:

    print("\n")
    print("=" * 80)
    print(case["name"])
    print("=" * 80)

    try:

        result = evaluation_graph.invoke(case)

        print(
            "Weighted Score:",
            result.get("weighted_score")
        )

        print(
            "Final Evaluation:",
            result.get("final_evaluation")
        )

        print(
            "Policy:",
            result.get("policy_analysis")
        )

        print(
            "Misconceptions:",
            result.get("misconceptions")
        )

    except Exception as e:

        print("FAILED:", str(e))

print("\nEDGE CASE TESTING COMPLETE")