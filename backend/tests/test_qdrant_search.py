from vector_store import retrieve


queries = [

    "backpropagation",

    "gradient descent",

    "loss function",

    "neural networks"
]

for q in queries:

    print("\n")
    print("=" * 50)
    print(q)
    print("=" * 50)

    print(
        retrieve(q)
    )