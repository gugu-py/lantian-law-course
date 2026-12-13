"""Run with Python and Playwright Chromium. No network requests to external sites."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
import os

root = Path(__file__).resolve().parents[1] / "public"
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root)))
Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/"
with sync_playwright() as w:
    browser = w.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"),args=["--disable-gpu"])
    ctx = browser.new_context(permissions=["clipboard-read","clipboard-write"],color_scheme="light")
    page = ctx.new_page()
    errors = []
    page.on("pageerror",lambda x:errors.append(str(x)))
    page.set_default_timeout(4000)
    def visit(h):
        page.goto(url+"#"+h)
        page.wait_for_function("h=>location.hash.slice(1)===h && document.querySelector('main')!==null",arg=h)
        page.wait_for_timeout(60)
        assert page.evaluate("document.body.scrollWidth<=innerWidth"),h
    def copy(selector, expected):
        page.locator(selector).first.click()
        content=page.evaluate("navigator.clipboard.readText()")
        assert expected in content and "https://" in content,(expected,content[:140])
        return content
    visit("home")
    page.click("#scheme")
    page.reload()
    assert page.evaluate("document.documentElement.dataset.mode")== "dark"
    assert page.evaluate("dictionary.every(w=>pairs[w.name].length===2&&reasons[w.name].length===3)")
    assert page.evaluate("lawByStep.flat().every(i=>sources[i]&&sources[i][1].startsWith('https'))")
    for size in [320,375,768,1024,1280]:
        page.set_viewport_size({"width":size,"height":820})
        for route in ["home","0-2","case","concepts","practice","read-0","guide","notes"]:
            visit(route)
    visit("concepts")
    page.fill("input","对价")
    copy(".copyAction","对价")
    page.get_by_role("button",name="对价",exact=True).click()
    assert not page.locator("dialog .compareAnswer").evaluate("e=>e.open")
    content=copy("dialog .copyAction","过去的劳动")
    assert "书店须按约给书" in content and "材料链接" in content
    page.click("dialog .compareAnswer>summary")
    page.keyboard.press("Escape")
    visit("0-2")
    page.locator(".opt").first.click()
    content=copy("#feedback+.copyAction","我的作答")
    assert "B．" in content and "C．" in content and "材料链接" in content
    copy("article .copyAction","参考答案")
    page.fill("#reflection","独立答案AAA")
    copy("#reflection+.copyAction","独立答案AAA")
    for route,field in [("0-3","textarea"),("read-0","textarea"),("practice","textarea"),("think-17","textarea")]:
        visit(route)
        page.locator(field).first.fill("测试输入BBB")
        content=copy("textarea+.copyAction","测试输入BBB")
        assert "独立答案AAA" not in content and "材料链接" in content
    visit("guide")
    copy(".page>details:not(.sourceCard)+.copyAction","谁在说话")
    visit("notes")
    copy(".entry:has(a[href=\"#think-2\"]) .copyAction","独立答案AAA")
    assert not errors,errors
    print("PASS")
    browser.close()
server.shutdown()
