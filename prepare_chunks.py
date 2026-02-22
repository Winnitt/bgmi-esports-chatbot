import pickle

def chunk_text(text, chunk_size=400, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks

with open("raw_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

chunks = chunk_text(text)

with open("chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

print(f"{len(chunks)} chunks saved to chunks.pkl")