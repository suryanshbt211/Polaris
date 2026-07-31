from workflows.evaluation_graph import evaluation_graph


TEST_CASES = [

    {
        "name": "Excellent Answer",

        "question":
        "Explain the backpropagation algorithm used in neural network training.",

        "answer":
        """
        Backpropagation is a supervised learning algorithm used for training
        neural networks.

        During forward propagation, inputs move through layers and generate
        predictions.

        A loss function calculates prediction error.

        Using the chain rule, gradients are computed and propagated backward.

        Gradient descent updates weights and biases to minimize loss.

        This process repeats until convergence.
        """,

        "rubric":
        "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",

        "course_code":
        "CS601"
    },

    {
        "name": "Average Answer",

        "question":
        "Explain the backpropagation algorithm used in neural network training.",

        "answer":
        """
        Backpropagation calculates gradients and updates weights.
        It helps reduce error.
        """,

        "rubric":
        "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",

        "course_code":
        "CS601"
    },

    {
        "name": "Poor Answer",

        "question":
        "Explain the backpropagation algorithm used in neural network training.",

        "answer":
        """
        Neural networks are used in AI.
        """,

        "rubric":
        "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",

        "course_code":
        "CS601"
    },

    {
        "name": "Empty Answer",

        "question":
        "Explain the backpropagation algorithm used in neural network training.",

        "answer":
        "",

        "rubric":
        "Correctness:40%, Completeness:30%, Understanding:20%, Examples:10%",

        "course_code":
        "CS601"
    }
]


results_summary = []

for case in TEST_CASES:

    print("\n")
    print("=" * 100)
    print(case["name"])
    print("=" * 100)

    try:

        result = evaluation_graph.invoke(case)

        print("\nREFERENCE KNOWLEDGE")
        print("-" * 50)
        print(result.get("reference_knowledge"))

        print("\nCORRECTNESS")
        print("-" * 50)
        print(result.get("correctness"))

        print("\nCOMPLETENESS")
        print("-" * 50)
        print(result.get("completeness"))

        print("\nUNDERSTANDING")
        print("-" * 50)
        print(result.get("understanding"))

        print("\nEXAMPLES")
        print("-" * 50)
        print(result.get("examples"))

        print("\nNUMERIC SCORES")
        print("-" * 50)

        print(
            "Correctness Score:",
            result.get("correctness_score")
        )

        print(
            "Completeness Score:",
            result.get("completeness_score")
        )

        print(
            "Understanding Score:",
            result.get("understanding_score")
        )

        print(
            "Examples Score:",
            result.get("examples_score")
        )

        print(
            "Weighted Score:",
            result.get("weighted_score")
        )

        print("\nFINAL EVALUATION")
        print("-" * 50)

        print(
            result.get("final_evaluation")
        )

        print("\nBLOOM ANALYSIS")
        print("-" * 50)

        print(
            result.get("bloom_analysis")
        )

        print("\nCOURSE OUTCOMES")
        print("-" * 50)

        print(
            result.get("outcome_analysis")
        )

        print("\nPOLICY ANALYSIS")
        print("-" * 50)

        print(
            result.get("policy_analysis")
        )

        print("\nMISCONCEPTIONS")
        print("-" * 50)

        print(
            result.get("misconceptions")
        )

        results_summary.append(
            {
                "name": case["name"],
                "score": result.get("weighted_score")
            }
        )

    except Exception as e:

        print("\nTEST FAILED")
        print(e)

        results_summary.append(
            {
                "name": case["name"],
                "score": "FAILED"
            }
        )


print("\n")
print("=" * 100)
print("FINAL TEST SUMMARY")
print("=" * 100)

for row in results_summary:

    print(
        f"{row['name']} --> {row['score']}"
    )

print("\nALL TESTS COMPLETED")