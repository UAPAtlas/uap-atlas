#!/usr/bin/env python3
"""End-to-end browser smoke test for the publicly deployed V2 workspace."""
from playwright.sync_api import sync_playwright
BASE="https://uapatlas.github.io/uap-atlas/v2/index.html?rev=2.3.2"
routes={"atlas":"atlas","intelligence":"overview","atlas/case/BF-2008-SV-01":"registry","atlas/case/BF-1964-PR-01":"registry","atlas/case/BF-1952-DC-01":"registry","intelligence/patterns":"correlation","intelligence/connections":"network","intelligence/research/sources":"intake","blackfile":"blackfile"}
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    for width,height in [(1440,900),(390,844)]:
        page=browser.new_page(viewport={"width":width,"height":height})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        for path,view in routes.items():
            response=page.goto(BASE+"#"+path,wait_until="domcontentloaded",timeout=30000)
            if response is not None: assert response.ok,(path,response.status)
            page.locator("#content[data-view='"+view+"']").wait_for(timeout=30000)
            page.locator("#status").wait_for(state="hidden")
            if path=="atlas":
                page.locator(".map-workspace[data-integrated=true]").wait_for(timeout=30000)
                page.frame_locator(".atlas-frame").locator("#atlasSvg").wait_for()
            if path=="atlas/case/BF-2008-SV-01":
                assert "Stephenville" in page.locator(".detail h2").inner_text()
                assert page.get_by_text("FAA dataset recovery research",exact=True).count()==1
        assert not errors,(width,errors)
        page.close()
    browser.close()
print("Live V2 browser smoke passed: desktop and mobile, nine routes, map and research dossiers.")
