from crawler import crawl_page

url = "https://esports.battlegroundsmobileindia.com/PastTournaments/BGIS_2023"

text = crawl_page(url)

print(text[:2000])  
