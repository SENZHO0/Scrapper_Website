from urllib.request import urlopen
from bs4 import BeautifulSoup

def extract_info(soup):
    res = []
    titles = soup.find_all("a", class_= "advert__content-title")

    for title in titles:
        parent = title.find_parent("div", class_="advert__content")
        price_tag = parent.find("a", class_="advert__content-price _not-title")

        price = price_tag.text.strip().replace(" ", "") if price_tag else None
        data = title.text.strip().split(", ")

        res.append({
            "rooms": data[0] if len(data) > 0 else None,
            "floor": data[1] if len(data) > 1 else None,
            "area": data[2] if len(data) > 2 else None,
            "location": data[3] if len(data) > 3 else None,
            "price": price
        })
    return res

for i in range(1, 4):
    url = f"https://somon.tj/nedvizhimost/arenda-kvartir/?page={i}"
    html_content = urlopen(url)
    soup = BeautifulSoup(html_content)
    res = extract_info(soup)

    print(f"\nHere is the parsing result of: {url}\n| Room | Floor | Area | Location | Price |")
    
    for i in range(len(res)):
        j = res[i]
        print(f'{i+1}. {j["rooms"]}, {j["floor"]}, {j["area"]}, {j["location"]}, {j["price"]}')