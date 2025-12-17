import httpx
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def fetch_html(url:str)->str:
    response=httpx.get(url,timeout=10)
    response.raise_for_status()
    return response.text 

def extract_meta(soup:BeautifulSoup,url:str)->dict:
    title=soup.title.string.strip() if soup.title else ""

    description=""
    desc=soup.find("meta",attrs={"name":"description"})
    if desc:
        description=desc.get("content","")

    language=soup.html.get("lang") if soup.html else ""

    canonical=None
    cano=soup.find("link",rel="canonical")
    if cano:
        canonical=cano.get("href")

    return{
        "title":title,
        "description":description,
        "language":language,
        "canonical":canonical
    }

def extract_links(soup):
    links = []
    for a in soup.find_all("a", href=True):
        links.append({
            "text": a.get_text(strip=True),
            "href": a["href"]
        })
    return links


def extract_images(soup):
    images = []
    for img in soup.find_all("img", src=True):
        images.append({
            "alt": img.get("alt", ""),
            "src": img["src"]
        })
    return images

def extract_lists(soup):
    lists = []
    for ul in soup.find_all(["ul", "ol"]):
        items = [li.get_text(strip=True) for li in ul.find_all("li")]
        if items:
            lists.append(items)
    return lists

def extract_tables(soup):
    tables = []
    for table in soup.find_all("table"):
        rows = []
        for tr in table.find_all("tr"):
            cells = [td.get_text(strip=True) for td in tr.find_all(["td", "th"])]
            if cells:
                rows.append(cells)
        if rows:
            tables.append(rows)
    return tables



def extract_sections(soup:BeautifulSoup,url:str)->list:
    sections=[]
    blocks=soup.find_all(["section","main","article","div"])

    indx=0
    for block in blocks:
        text=block.get_text(strip=True)

        if len(text)<50:
            continue

        sections.append({
            "id":f"section-{indx}",
            "type":block.name,
            "label":text[:40],
            "sourceUrl":url,
            "content":{
                "headings":[],
                "text":text,
                "links":extract_links(block),
                "images":extract_images(block),
                "lists":extract_lists(block),
                "tables":extract_tables(block)
                
            },
            "rawHtml":str(block)[:1000],
            "truncated":True

        })
        indx+=1

    return sections
