from workflows.evaluation_graph import evaluation_graph


TEST_CASES = [
    {
        "name": "Excellent Answer",
        "expected_min": 7,
        "expected_max": 10,
        "state": {
            "question": "Explain Backpropagation Algorithm",
            "answer": """
Backpropagation is a supervised learning algorithm used to train neural networks.

Step 1:
Input passes through the network using forward propagation.

Step 2:
Predicted output is compared with actual output using a loss function.

Step 3:
The error is propagated backward using the chain rule to compute gradients.

Step 4:
Gradient descent updates weights and biases.

The process repeats until loss is minimized.

Example:
If a neural network predicts 0.8 while actual output is 1.0, the loss is calculated and weights are adjusted accordingly.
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
    },

    {
        "name": "Average Answer",
        "expected_min": 3,
        "expected_max": 7,
        "state": {
            "question": "Explain Backpropagation Algorithm",
            "answer": """
Backpropagation is used to train neural networks.

It calculates gradients and updates weights to reduce error.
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
    },

    {
        "name": "Poor Answer",
        "expected_min": 0,
        "expected_max": 3,
        "state": {
            "question": "Explain Backpropagation Algorithm",
            "answer": """
Neural networks are used in AI.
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
    },

    {
        "name": "Empty Answer",
        "expected_min": 0,
        "expected_max": 0,
        "state": {
            "question": "Explain Backpropagation Algorithm",
            "answer": "",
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
    }
]


def run_test(case):

    print("\n" + "=" * 100)
    print(case["name"])
    print("=" * 100)

    result = evaluation_graph.invoke(
        case["state"]
    )

    score = result["weighted_score"]

    print("\nScore:", score)

    passed = (
        case["expected_min"]
        <= score
        <= case["expected_max"]
    )

    print(
        "PASS"
        if passed
        else "FAIL"
    )

    return passed


def main():

    total = len(TEST_CASES)

    passed = 0

    for case in TEST_CASES:

        if run_test(case):
            passed += 1

    print("\n" + "=" * 100)
    print("PRODUCTION READINESS REPORT")
    print("=" * 100)

    print(f"Passed: {passed}/{total}")

    readiness = (
        passed / total
    ) * 100

    print(
        f"Readiness: {readiness:.2f}%"
    )

    if readiness == 100:
        print("\nSYSTEM READY FOR FRONTEND INTEGRATION")
    else:
        print("\nSYSTEM NOT READY")


if __name__ == "__main__":
    main()