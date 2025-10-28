import os
from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()

    # Get the absolute path to the HTML files
    index_path = "file://" + os.path.abspath("index.html")
    form_path = "file://" + os.path.abspath("form.html")

    # Verify the main page
    page.goto(index_path)
    page.set_viewport_size({"width": 375, "height": 667}) # iPhone SE
    page.screenshot(path="jules-scratch/verification/main-mobile.png")
    page.set_viewport_size({"width": 1024, "height": 768}) # iPad
    page.screenshot(path="jules-scratch/verification/main-desktop.png")

    # Verify the form page
    page.goto(form_path)
    page.set_viewport_size({"width": 375, "height": 667}) # iPhone SE
    page.screenshot(path="jules-scratch/verification/form-mobile.png")
    page.set_viewport_size({"width": 1024, "height": 768}) # iPad
    page.screenshot(path="jules-scratch/verification/form-desktop.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)