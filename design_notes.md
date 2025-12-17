## 1.Design Notes – Lyftr AI Scraper (Stage A)

-firstly we will check if it is possible to do static scraping 
-will be exracting all the information using beautifulsoup4 and lxml
-if not only then we will be doing js scrapping using a popular python framework i.e. playwright
-and then finally will be returning json response having all the required information having fields
    url
    scrapedAt
    meta
    sections
    interactions
    errors


## 2. Scraping Strategy

### Static Scraping
- Implemented using `httpx` and `BeautifulSoup`
- Faster and resource-efficient
- Works well for traditional HTML pages

### JavaScript Scraping
- Implemented using `Playwright`
- Triggered only when static scraping fails
- Simulates real user behavior:
  - Page load
  - Scrolling (depth ≥ 3)
  - Optional button clicks

This hybrid approach balances performance and coverage.

---

## 3.Wait Startegy
-while doing js scraping a timeout of 30s is done to avoid infinite parsing
-while updating the number of scrolls or clicks , a sleep of 2s is done to have smooth flow

## 4. click and scroll strategy
-selectors of show more or load more button has bee provided to the user
-If you click that button then click feature of interactions will be increased
-Number of scrolls will also be counted based on how many scrolls you have done according to the height of the    window
-Maximum scrolls have been taken as 10

## 5. Section grouping and Logic

- Content blocks are extracted from semantic HTML tags:
  - `section`, `article`, `main`, `div`
- Each section contains:
  - label
  - text content
  - raw HTML (truncated)

---

## 6.Filtering noise 
- Very small text blocks(blocks of less than 50 characters) are ignored to reduce noise






