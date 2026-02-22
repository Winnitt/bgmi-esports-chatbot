

from embedder import get_embedding
from database import get_connection

def search_similar_chunks(question, top_k=3):
    embedding = get_embedding(question)

    # Convert embedding list to pgvector string format
    embedding_str = "[" + ",".join(map(str, embedding)) + "]"

    conn = get_connection()
    cur = conn.cursor()

    filter_clause = ""
    
    if "bgis 2023" in question.lower():
        filter_clause = "WHERE source ILIKE '%BGIS_2023%'"
    elif "bmps 2024" in question.lower():
        filter_clause = "WHERE source ILIKE '%BMPS_2024%'"

    query = f"""
        SELECT content, source
        FROM documents
        {filter_clause}
        ORDER BY embedding <-> '{embedding_str}'
        LIMIT {top_k}
    """

    cur.execute(query)

    results = cur.fetchall()
    cur.close()
    conn.close()

    return results
