import time
import requests
from bs4 import BeautifulSoup
import json
import re
from urllib.parse import urljoin
session = requests.Session()
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
})


BASE_URL = "https://www.wihast.at/haeuser/"

def get_all_links():
    try:
        r = session.get(BASE_URL, timeout=10)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "lxml")
        links = set()
        for a in soup.select("a.text-dark.text-decoration-none[href]"):
            href = a["href"]
            full_url = urljoin(BASE_URL, href) # Умная склейка ссылок
            links.add(full_url)
        return list(set(links))
    except Exception as e:
        print(f"[ERROR] Ошибка при получении ссылок: {e}")
        return []
    
def parse_branch(url):
    try:
        r = session.get(url, timeout=10)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "lxml")

        title_tag = soup.select_one(".text.position-relative")
        title = title_tag.get_text(strip=True) if title_tag else None
        
        location_tag = soup.select_one(".dorm__header_address")
        location = location_tag.get_text(strip=True) if location_tag else None

        description_tag = soup.select_one(".dorm-header-intro")
        description = description_tag.get_text()[:-1] if description_tag else ""
        
        facilities = [i.get_text(strip=True) for i in soup.select(".icon-label.h5") if "Monat" not in i.get_text()]
        roomtype = [i.get_text(strip=True) for i in soup.select(".icon-wrap.mb-2 small")]
        
        prices_raw = [i.get_text(strip=True) for i in soup.select(".col-12.col-md-4 .icon-label.h5")]
        prices = []
        for p in prices_raw:
            match = re.search(r'(\d+[.,]?\d*)', p)
            prices.append(match.group(1) if match else "None")
        
        if len(roomtype) != len(prices):
            print(f"[WARN] Количество типов комнат и цен не совпадает: {url}")
        else:
            pricing = dict(zip(roomtype, prices))

        # Photos
        photos = set()
        for a in soup.select('[data-fancybox="gallery"]'):
            if a.get("href"):
                photos.add(urljoin(url, a["href"]))
            if a.get("data-src"):
                photos.add(urljoin(url, a["data-src"]))

        for div in soup.select("[style*='background-image']"):
            style = div.get("style")
            if "url(" in style:
                photos.add(urljoin(url, style.split("url(")[1].split(")")[0].replace("'", "").replace('"', "")))
        
        phone_tag = soup.select_one('a[href^="tel:"]')
        phone = phone_tag.get_text(strip=True).replace(" ", "") if phone_tag else "Not Found"
        
        email_tag = soup.select_one('a[href^="mailto:"]')
        email = email_tag.get_text(strip=True) if email_tag else "Not Found"

        print(f'[INFO] Успешно: {title}')
        return {
            "url": url,
            "title": title,
            "location": location,
            "description": description,
            "facilities": facilities,
            "pricing": pricing,
            "photos": list(photos),
            "phone": phone,
            "email": email
        }
    
    except Exception as e:
        print(f"Ошибка парсинга {url}: {e}")
        return None
    
def crawl():
    print("Начинаем сбор ссылок...")
    data = []
    links = get_all_links()
    print(f"Найдено общежитий: {len(links)}")
    for i, link in enumerate(links, 1):
        result = parse_branch(link)
        if result:
            print(f"[INFO] Обработка {result['title']}")
            data.append(result)
        else:
            print(f"[ERROR] in {link}")
        time.sleep(1)
    try:
        with open('json.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("error", e)
    return data

crawl()

# links = get_all_links()
# data = []
# for link in links:
#     data.append(parse_branch(link))
# try:
#     with open('json.json', 'w', encoding='utf-8') as f:
#         json.dump(data, f, ensure_ascii=False, indent=2)
# except:
#     print("error")

# data = [{'url': 'https://www.wihast.at/haeuser/studentinnenwohnhaus-tendlergasse-1090-wien/', 'title': 'StudentInnenwohnhaus Tendlergasse', 'location': '1090  Wien, Tendlergasse 12', 'description': 'Das Wohnhaus befindet sich mitten im 9. Wiener Bezirk Alsergrund und bietet neben seiner idealen Lage zum Studieren auch eine optimale Anbindung fürs Shoppen und Party. Meduni, Universitätszahnklinik und die Hauptuni sind in wenigen Minuten zu erreichen. Eine tolle Anbindung ist durch die U6 Währingerstraße sowie diverse Staßenbahn Linien ebenso gegeben!', 'facilities': ['Auto\xadabstellplatz', 'Fitnessraum', 'Gemeinschafts\xadraum', 'Internet', 'Lernraum', 'Musik\xadübungsraum', 'Partyraum', 'Rad\xadabstellraum', 'Sauna', 'Terrasse', 'Waschküche'], 'pricing': {'Platz in Garconniere': '319'}, 'photos': ['https://www.wihast.at/wp-content/uploads/2020/04/20170706105213©Stephan_Doleschal-e1530516434126-1200x800.jpg', 'https://www.wihast.at/wp-content/uploads/2020/04/20170706123628©Stephan_Doleschal-e1530516539139-1200x800.jpg', 'https://www.wihast.at/wp-content/uploads/2020/04/20170706134858©Stephan_Doleschal-e1530516180343-1200x600.jpg', 'https://www.wihast.at/wp-content/uploads/2020/04/20170706112551©Stephan_Doleschal-e1530516619509-1200x800.jpg', 'https://www.wihast.at/wp-content/uploads/2020/04/20170706102452©Stephan_Doleschal-e1530516458549-1200x800.jpg', 'https://www.wihast.at/wp-content/uploads/2020/04/20170706104500©Stephan_Doleschal-e1530516474187-1200x800.jpg', 'https://www.wihast.at/wp-content/uploads/2020/08/20170706111559©Stephan_Doleschal-1200x800.jpg', 'https://www.wihast.at/wp-content/uploads/2020/04/20170706095301©Stephan_Doleschal-scaled-1200x800.jpg', 'https://www.wihast.at/wp-content/uploads/2020/04/20170706122836©Stephan_Doleschal-e1530516580422-1200x800.jpg', 'https://www.wihast.at/wp-content/uploads/2020/04/20170706095112©Stephan_Doleschal-e1530516275490-1200x800.jpg', 'https://www.wihast.at/wp-content/uploads/2020/04/20170706123315©Stephan_Doleschal-e1530516558866-1200x800.jpg', 'https://www.wihast.at/wp-content/uploads/2020/04/20170706110118©Stephan_Doleschal-e1530516505814-1200x800.jpg', 'https://www.wihast.at/wp-content/uploads/2020/08/20170706134948©Stephan_Doleschal-1200x800.jpg'], 'phone': '+4315970662', 'email': 'info@wihast.at'}]
# with open('temp.json', 'w') as f:
#     json.dump(data[0], f, ensure_ascii=False, indent=2)
# print(data)
# for i in data[0]["pricing"]:
#     print(i)