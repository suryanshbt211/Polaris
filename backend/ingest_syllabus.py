from vector_store import (
    create_collection,
    add_chunk
)

create_collection()

chunks = [
    "Backpropagation computes gradients using chain rule",
    "Gradient descent updates weights",
    "Forward propagation computes predictions",
    "Loss functions measure prediction error"
]

for idx, chunk in enumerate(chunks):
    add_chunk(idx, chunk)

print("Syllabus ingested")