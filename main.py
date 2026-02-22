import os
from loader import load_pdf, split_text
from embedder import get_embedding
from database import get_connection
from crawler import crawl_website



def insert_document(content, source, chunk_id, embedding):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO documents (content, source, chunk_id, embedding)
        VALUES (%s, %s, %s, %s)
        """,
        (content, source, chunk_id, embedding)
    )

    conn.commit()
    cur.close()
    conn.close()


def process_pdfs(folder_path="data"):
    for filename in os.listdir(folder_path):
        if filename.endswith(".pdf"):
            file_path = os.path.join(folder_path, filename)
            print(f"Processing {filename}...")

            text = load_pdf(file_path)
            chunks = split_text(text)

            for i, chunk in enumerate(chunks):
                embedding = get_embedding(chunk)
                insert_document(chunk, filename, i, embedding)

            print(f"{filename} stored successfully!")



def process_website():
    seed_urls = [
        "https://esports.battlegroundsmobileindia.com/",
        "https://esports.battlegroundsmobileindia.com/PastTournaments/BGIS_2023",
        "https://esports.battlegroundsmobileindia.com/PastTournaments/BMIC_2025",
        "https://esports.battlegroundsmobileindia.com/PastTournaments/BMSD_2025",
        "https://esports.battlegroundsmobileindia.com/PastTournaments/BMPS_2025",
        "https://esports.battlegroundsmobileindia.com/PastTournaments/BGIS_2025",
        "https://esports.battlegroundsmobileindia.com/PastTournaments/BMPS_2024",
        "https://esports.battlegroundsmobileindia.com/PastTournaments/BGIS_2024",
        "https://esports.battlegroundsmobileindia.com/PastTournaments/BMPS_2023",
    ]

    website_data = crawl_website(seed_urls, max_pages=200)

    for url, text in website_data:
        chunks = split_text(text)

        for i, chunk in enumerate(chunks):
            embedding = get_embedding(chunk)
            insert_document(chunk, url, i, embedding)

    print("Website content stored successfully!")

           

           

if __name__ == "__main__":
    process_pdfs()
    process_website()
    print("All data processed!")

