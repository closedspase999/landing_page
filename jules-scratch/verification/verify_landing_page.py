import os
from playwright.sync_api import sync_playwright, Page, expect

def test_landing_page(page: Page):
    # Navigate to the local HTML file
    file_path = os.path.abspath("index.html")
    page.goto(f"file://{file_path}")

    # Verify that the main heading is visible
    heading = page.get_by_role("heading", name="BYD Yuan под заказ из Китая")
    expect(heading).to_be_visible()

    # Take a screenshot for visual verification
    page.screenshot(path="jules-scratch/verification/verification.png")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    test_landing_page(page)
    browser.close()