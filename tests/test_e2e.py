import subprocess, sys, time, urllib.request
from playwright.sync_api import expect

def test_page(page):
    server = subprocess.Popen([sys.executable, "-m", "uvicorn", "app:app", "--port", "8765"])
    try:
        for _ in range(60):
            try:
                urllib.request.urlopen("http://127.0.0.1:8765/health")
                break
            except OSError:
                time.sleep(0.5)
        page.goto("http://127.0.0.1:8765")
        page.click("#go")
        expect(page.locator("#out")).to_contain_text("setosa")
    finally:
        server.terminate()
