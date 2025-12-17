from bs4 import BeautifulSoup
from datetime import datetime,timezone
from fastapi import FastAPI,Body

from app.scraper.static_parser import fetch_html,extract_sections,extract_meta
from app.scraper.js_parser import fetch_html_with_js

from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import Request

templates = Jinja2Templates(directory="templates")
app=FastAPI()
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})



@app.get('/healthz')
def healthz():
    return {"status":"ok"}

@app.post("/scrape")
async def scrape(payload: dict = Body(..., example={"url": "https://example.com"})):
    url = payload.get("url")

    if not url or not url.startswith("http"): 
        return {"error": "Invalid URL. Only http(s) URLs allowed."}

    interactions = {
            "clicks": [],
            "scrolls": 0,
            "pages": [url]
        }
    errors = []
    js_errors = []
    # 1. Attempt Static Scraping [cite: 178]
    try:
        html = fetch_html(url)
    except Exception as e:
        html = ""
        errors.append({"message": str(e), "phase": "fetch"})

    soup = BeautifulSoup(html, "lxml")
    sections = extract_sections(soup, url)

    # 2. Heuristic: If no sections found, fall back to Playwright 
    strategy = "static"
    if not sections or len(soup.get_text()) < 500:
        strategy = "js"
        js_html, js_interactions,js_errors = await fetch_html_with_js(url)
        

        if js_html:
            html = js_html
            soup = BeautifulSoup(html, "lxml")
            sections = extract_sections(soup, url)
            interactions=js_interactions
            

    meta = extract_meta(soup, url)
    errors.extend(js_errors)

    # 3. Final Response Construction [cite: 60-112]

    
    return {
        "result": {
            "url": url,
            "scrapedAt": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
            "meta": meta,
            "sections": sections if sections else [], 
            "interactions": interactions,
            "errors": errors
        }
    }