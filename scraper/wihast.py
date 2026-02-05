# from bs4 import BeautifulSoup

# from urls import urls

# import requests
# import json

# session = requests.Session()

# def check_links():
#     url = 'https://www.wihast.at/en/dormitories/'
#     response = requests.get(url)
#     soup = BeautifulSoup(response.text, 'lxml')
#     for a in soup.find_all('a',class_='text-dark text-decoration-none'):
#         href=a.get('href')
#         if href:
#             with open('urls.py', 'a') as f:
#                 f.write("'" + href + "',\n")

# def check_info():
#     data = []
#     for i in urls:
#         response = session.get(i, timeout=10)
#         soup = BeautifulSoup(response.text, 'lxml')
#         title = soup.find(class_="text position-relative").text
#         location = soup.find(class_="dorm__header_address mt-3 mb-4").text
#         facilities = soup.find(class_='row justify-content-center').find_all(class_='icon-label h5')
#         facilities = [i.get_text(strip=True) for i in facilities]
#         pricing = soup.find_all(class_='col-12 col-md-4 col-lg-3 col-xl-2 mb-4 mb-md-0')
#         pricing = [i.find(class_='icon-label h5').get_text(strip=True) for i in pricing]
#         photos = [i.get('href') for i in soup.find_all(attrs={'data-fancybox': 'gallery'}) if i.get('href')]
#         data.append({
#                     'url': i,
#                     'title': title,
#                     'location': (location[1:])[:-1],
#                     'facilities': facilities,
#                     'pricing': pricing,
#                     'photos': photos
#                 })
#     try:
#         with open('json.json', 'w', encoding='utf-8') as f:
#             json.dump(data, f, ensure_ascii=False, indent=2)
#     except:
#         print('Error occured')


import time
import requests
from bs4 import BeautifulSoup
import json
session = requests.Session()
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
})

def get_all_links():
    url = "https://www.wihast.at/haeuser/"
    r = session.get(url, timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "lxml")
    links = []
    for a in soup.select("a.text-dark.text-decoration-none[href]"):
        href = a["href"]
        if href.startswith("http"):
            links.append(href)
        else:
            links.append("https://www.wihast.at" + href)
    return list(set(links))
def parse_branch(url):
    r = session.get(url, timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "lxml")
    title = soup.select_one(".text.position-relative")
    location = soup.select_one(".dorm__header_address")
    description = soup.select_one(".dorm-header-intro")
    facilities = [i.get_text(strip=True) for i in soup.select(".icon-label.h5") if "Monat" not in i.get_text()]
    roomtype = [i.get_text(strip=True) for i in soup.select(".icon-wrap.mb-2 small")]
    prices = ["".join(filter(str.isdigit, i.get_text())) for i in soup.select(".col-12.col-md-4 .icon-label.h5")]
    pricing = dict(zip(roomtype, prices))
    photos = set()
    for a in soup.select('[data-fancybox="gallery"]'):
        if a.get("href"):
            photos.add(a["href"])
        if a.get("data-src"):
            photos.add(a["data-src"])
    for div in soup.select("[style*='background-image']"):
        style = div.get("style")
        if "url(" in style:
            photos.add(style.split("url(")[1].split(")")[0].replace("'", "").replace('"', ""))
    phone_tag = soup.select_one('a[href^="tel:"]')
    phone = phone_tag.get_text(strip=True) if phone_tag else "Nicht finden"
    email_tag = soup.select_one('a[href^="mailto:"]')
    email = email_tag.get_text(strip=True) if email_tag else "Nicht finden"
    data = {
        "url": url,
        "title": title.get_text(strip=True) if title else None,
        "location": location.get_text(strip=True) if location else None,
        "description": description.get_text(strip=True),
        "facilities": facilities,
        "pricing": pricing,
        "photos": list(photos),
        "phone": phone.replace(" ", ""),
        "email": email
    }
    return data

def crawl():
    data = []
    links = get_all_links()
    for link in links:
        try:
            data.append(parse_branch(link))
            time.sleep(1)
        except:
            continue
    return data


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