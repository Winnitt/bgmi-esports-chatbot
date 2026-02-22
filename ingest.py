from crawler import crawl_page
from prepare_chunks import chunk_text
from embeddings import get_embedding
from database import get_connection

urls = [
    "https://esports.battlegroundsmobileindia.com/PastTournaments/BGIS_2023",
    "https://esports.battlegroundsmobileindia.com/PastTournaments/BMIC_2025",
    "https://esports.battlegroundsmobileindia.com/PastTournaments/BMSD_2025",
    "https://esports.battlegroundsmobileindia.com/PastTournaments/BMPS_2025",
    "https://esports.battlegroundsmobileindia.com/PastTournaments/BGIS_2025",
    "https://esports.battlegroundsmobileindia.com/PastTournaments/BMPS_2024",
    "https://esports.battlegroundsmobileindia.com/PastTournaments/BGIS_2024",
    "https://esports.battlegroundsmobileindia.com/PastTournaments/BMPS_2023"
]

conn = get_connection()
cur = conn.cursor()

for url in urls:
    print(f"Crawling: {url}")
    
    text = crawl_page(url)
    chunks = chunk_text(text)

    for chunk in chunks:
        embedding = get_embedding(chunk)

        cur.execute("""
            INSERT INTO documents (content, source, embedding)
            VALUES (%s, %s, %s)
        """, (chunk, url, embedding))

    print(f"Finished: {url}")

conn.commit()
cur.close()
conn.close()

print("All links inserted successfully!")
