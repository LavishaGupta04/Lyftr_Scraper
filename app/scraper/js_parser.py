from playwright.async_api import async_playwright
import asyncio

async def fetch_html_with_js(url: str):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()
        
        interactions = {
            "clicks": [],
            "scrolls": 0,
            "pages": [url]
        }
        errors = []
        all_html_segments = []

        try:
            await page.goto(url, wait_until="networkidle", timeout=30000)
            
            # --- Depth Logic: Infinite Scroll (Depth >= 3) --- 
            for i in range(10):
                # Record the scroll action 
                await page.evaluate("window.scrollBy(0, window.innerHeight)")
                interactions["scrolls"] += 1
                
                # Wait for potential lazy-loaded content 
                await asyncio.sleep(2) 
                
                # Capture current page state
                current_html = await page.content()
                all_html_segments.append(current_html)

            # --- Optional: "Load More" Click Flow --- 
            load_more_selectors = ["button:has-text('Load more')", "button:has-text('Show more')"]
            for selector in load_more_selectors:
                if await page.is_visible(selector):
                    await page.click(selector)
                    interactions["clicks"].append(selector) 
                    await asyncio.sleep(2)

            final_html = await page.content()
            
        except Exception as e:
            errors.append({"message": f"Interaction failed: {str(e)}", "phase": "render"})
            final_html = ""
        finally:
            await browser.close()
            
        return final_html, interactions, errors