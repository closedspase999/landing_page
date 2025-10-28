import asyncio
from playwright.async_api import async_playwright
import os

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # Verify index.html
        index_path = "file://" + os.path.abspath("index.html")
        await page.goto(index_path)
        await page.set_viewport_size({"width": 375, "height": 812})
        await page.screenshot(path="jules-scratch/verification/index_mobile.png")
        await page.set_viewport_size({"width": 1280, "height": 800})
        await page.screenshot(path="jules-scratch/verification/index_desktop.png")

        # Verify form.html
        form_path = "file://" + os.path.abspath("form.html")
        await page.goto(form_path)
        await page.set_viewport_size({"width": 375, "height": 812})
        await page.screenshot(path="jules-scratch/verification/form_mobile.png")
        await page.set_viewport_size({"width": 1280, "height": 800})
        await page.screenshot(path="jules-scratch/verification/form_desktop.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())