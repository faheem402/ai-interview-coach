import faiss
import numpy as np
import ollama


def load_data():
    with open("data.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()
    return [line.strip() for line in lines if line.strip()]

documents = load_data()

def get_embedding(text):
    response = ollama.embeddings(
        model="phi3",
        prompt=text
    )
    return np.array(response["embedding"], dtype="float32")

embeddings = np.array([get_embedding(doc) for doc in documents])
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

def retrieve(query, k=2):
    query_vec = get_embedding(query).reshape(1, -1)
    distances, indices = index.search(query_vec, k)
    return [documents[i] for i in indices[0]]

def ask_rag(question):
    context_docs = retrieve(question)
    context = "\n".join(context_docs)

    prompt = f"""

Answer briefly using this:

{context}

Question: {question}
"""

    response = ollama.chat(
        model="phi3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]