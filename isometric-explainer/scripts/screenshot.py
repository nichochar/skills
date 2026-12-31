"""Screenshot an explainer page after pressing some of its buttons.

Usage: python3 screenshot.py page.html out.png [css-selector ...]
Each selector is clicked in order, then the page runs 2.5 s before the
full-page screenshot. Prints any page errors. Needs: pip install playwright
&& playwright install chromium.
"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright

async def main(src, out, clicks):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1100, "height": 1400})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(pathlib.Path(src).resolve().as_uri())
        for sel in clicks:
            await pg.click(sel)
        await pg.wait_for_timeout(2500)
        await pg.screenshot(path=out, full_page=True)
        print("errors:", errs or "none")
        await b.close()

asyncio.run(main(sys.argv[1], sys.argv[2], sys.argv[3:]))
