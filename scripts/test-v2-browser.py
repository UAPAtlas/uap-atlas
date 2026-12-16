#!/usr/bin/env python3
"""Real Chromium visual and interaction smoke tests for the V2 research edition."""
from pathlib import Path
import os, json, subprocess, sys, time
from urllib.request import urlopen
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
out=root/"qa"/"v2-browser"
out.mkdir(parents=True,exist_ok=True)
server=subprocess.Popen([sys.executable,"-m","http.server","8765","--bind","127.0.0.1"],cwd=root,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    for i in range(50):
        try:
            urlopen("http://127.0.0.1:8765/v2/index.html",timeout=1).close()
            break
        except OSError:
            time.sleep(.2)
    else:
        raise RuntimeError("Local server unavailable")
    with sync_playwright() as pw:
        browser=pw.chromium.launch(headless=True)
        routes=["atlas","overview","registry","correlation","network","blackfile","intake","conflicts","queue"]
        hashes={"atlas":"atlas","overview":"intelligence","registry":"atlas/cases","correlation":"intelligence/patterns","network":"intelligence/connections","blackfile":"blackfile","intake":"intelligence/research/sources","conflicts":"blackfile/conflicts","queue":"intelligence/research/missing"}
        for width,height in [(1440,1000),(390,844),(768,1024)]:
            page=browser.new_page(viewport={"width":width,"height":height},reduced_motion="reduce",device_scale_factor=1)
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            base="http://127.0.0.1:8765/v2/index.html#"
            page.goto(base[:-1],wait_until="domcontentloaded")
            page.locator("#content[data-view=atlas]").wait_for(timeout=30000)
            assert page.locator(".mode-nav a").count()==3
            assert page.locator(".subnav").count()==0
            for route in routes:
                page.goto(base+hashes[route],wait_until="domcontentloaded")
                page.locator("#content[data-view='"+route+"']").wait_for(timeout=30000)
                page.locator("#status").wait_for(state="hidden")
                assert page.locator(".mode-nav [aria-current=page]").count()==1,route
                assert page.locator(".mode-nav a").count()==3,route
                assert page.locator("h1").count()==1,route
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 2"),(width,route,"horizontal overflow")
                if width in (1440,390):
                    page.evaluate("window.scrollTo(0,0)")
                    page.screenshot(path=str(out/f"{width}-{route}-initial.png"),full_page=False,animations="disabled")
                if route=="overview":
                    assert page.locator(".analysis-choice").count()==2
                    assert page.locator(".optional-research[open]").count()==0
                    assert page.locator(".hero").count()==0
                if route=="atlas":
                    page.locator(".map-workspace[data-integrated=true]").wait_for(timeout=30000)
                    assert page.frame_locator(".atlas-frame").locator("#atlasSvg").count()==1
                if route=="registry":
                    page.get_by_placeholder("Case, source ID, place, feature…").fill("BF-2004-NM-01")
                    page.locator(".case").first.wait_for()
                    assert page.locator(".case").count()==1
                    page.locator(".case").first.click()
                    assert "Nimitz" in page.locator(".detail h2").inner_text()
                    assert page.locator(".detail .evidence-figure figcaption").count()==1
                    assert page.locator(".verification[open]").count()==0
                    page.locator(".verification > summary").click()
                    assert page.locator(".verification[open]").count()==1
                if route=="correlation":
                    assert page.locator(".optional-research[open]").count()==0
                    assert page.locator(".feature-summary").count()<=12
                    page.get_by_role("button",name="Show all 53 patterns").click()
                    assert page.locator(".feature-summary").count()==53
                    page.get_by_role("button",name="Show fewer patterns").click()
                    page.locator(".optional-research > summary").first.click()
                    assert page.locator(".optional-research[open]").count()==1
                if route=="network":
                    page.locator(".network-diagram [data-node]").first.wait_for()
                    graph_nodes=page.locator(".network-diagram [data-node]")
                    assert graph_nodes.count()<=8
                    if width<=700:
                        assert page.locator(".graph-compact").count()==1
                        assert page.locator(".graph-scroll").evaluate("(e)=>e.scrollWidth<=e.clientWidth+2")
                    rectangles=page.locator(".network-diagram [data-node] rect").evaluate_all("(els)=>els.map(e=>{const r=e.getBoundingClientRect();return {l:r.left,r:r.right,t:r.top,b:r.bottom}})")
                    for i,a in enumerate(rectangles):
                        for b in rectangles[i+1:]:
                            assert not (a["l"]<b["r"] and b["l"]<a["r"] and a["t"]<b["b"] and b["t"]<a["b"]), "Overlapping constellation nodes"
                    graph_nodes.last.click()
                    assert page.locator(".network-diagram [aria-current=true]").count()==1
                    assert page.locator(".network-inspector a.action").count()==1
                    assert page.locator("#content[data-view=network]").count()==1
                if route=="blackfile":
                    assert page.locator(".question-constellation .question-node").count()==7
                    for i in range(7):
                        page.locator(".question-node").nth(i).click()
                        assert page.locator(".question-node[aria-pressed=true]").count()==1
                if route=="conflicts":
                    assert page.locator(".comparison").count()==2
                if route=="intake":
                    assert page.locator(".intake-record").count()==12
                if width in (1440,390):
                    page.screenshot(path=str(out/f"{width}-{route}.png"),full_page=False,animations="disabled")
            assert not errors,(width,errors)
            page.close()
        browser.close()
    print("V2 Chromium browser checks passed: 9 routes at 3 viewport sizes; case selection, evidence constellation, Blackfile, contradictions and intake.")
finally:
    server.terminate()
    try:server.wait(timeout=5)
    except subprocess.TimeoutExpired:server.kill()
