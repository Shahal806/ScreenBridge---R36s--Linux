"""Optional smoke test. Install playwright and Chromium, then run python tests/browser_tablet.py."""
import shutil

from playwright.sync_api import sync_playwright
from test_server_e2e import ServerThread


with ServerThread(extra_port="") as server, sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    page = browser.new_page(viewport={"width": 1024, "height": 600}, has_touch=True)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.set_default_timeout(8000)
    page.add_init_script("""
      window.WebSocket = class extends WebSocket {
        constructor(...args) {
          super(...args);
          window.link = this;
          if (window.offline) this.close();
        }
      };
    """)
    page.goto(f"http://127.0.0.1:{server.port}/")
    screen = page.locator("#screen")
    screen.wait_for()
    for width, height in [(1024, 600), (600, 1024), (1024, 490)]:
        page.set_viewport_size({"width": width, "height": height})
        page.wait_for_timeout(300)
        box = page.locator("#btn-settings").bounding_box()
        assert box and min(box["width"], box["height"]) >= 44
        assert box["x"] + box["width"] <= width
    page.evaluate("window.offline = true; link.close()")
    page.locator("#idle-sub").filter(has_text="Wi-Fi").wait_for()
    page.locator("#idle-main").tap()
    page.locator("#idle-sub").filter(has_text="Wi-Fi").wait_for()
    page.evaluate("window.offline = false")
    screen.wait_for()
    page.locator("#btn-play").tap()
    page.locator("#idle-main").tap()
    screen.wait_for()
    # Stall only the next handshake, then let the real browser reconnect.
    page.evaluate("""
      const Real = window.WebSocket;
      window.WebSocket = class {
        static CONNECTING = 0;
        readyState = 0;
        close() { window.WebSocket = Real; this.onclose(); }
      };
      link.close();
    """)
    page.locator("#idle-title").filter(has_text="Conectando").wait_for()
    screen.wait_for(timeout=16000)
    assert not errors, errors
    browser.close()
