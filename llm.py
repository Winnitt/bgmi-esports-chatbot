import requests
from datetime import datetime

def ask_llm(context, question):
    today = datetime.now().strftime("%B %d, %Y")

    prompt = f"""
    Today's date is {today}.

    Answer ONLY from the provided context.
    If answer not in context, say "I don't know."

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3:mini",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]