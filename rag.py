from embeddings import get_embeddings
from vector_store import VectorStore
from llm import ask_llm

class RAG:
    def __init__(self, chunks):
        self.embeddings = get_embeddings(chunks)
        self.store = VectorStore(len(self.embeddings[0]))
        self.store.add(self.embeddings, chunks)

    def query(self, question):
        query_embedding = get_embeddings([question])[0]
        results = self.store.search(query_embedding)
        context = "\n".join(results)

        print("TOP RETRIEVED CHUNKS:")
        print(context[:1000])  

        return ask_llm(context, question)