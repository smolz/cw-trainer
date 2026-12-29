from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    for n,(w,h) in {'legion':(1280,752),'iphone':(393,852),'small':(320,568)}.items():
        g=b.new_context(viewport={'width':w,'height':h},color_scheme='dark').new_page(); g.goto('file://@APP@/index.html')
        chk="(sel)=>{const s=document.querySelector(sel);const bs=[...s.querySelectorAll('button')];return {fits:s.scrollWidth<=s.clientWidth+1&&s.getBoundingClientRect().right<=innerWidth,oneLine:bs.every(x=>x.getBoundingClientRect().height<60),w:Math.round(s.getBoundingClientRect().width)}}"
        print(n,'receive',g.evaluate(chk,"[aria-label='Show dits and dahs']"))
        if n=='legion': g.locator("[aria-label='Show dits and dahs']").scroll_into_view_if_needed(); g.screenshot(path='@TMP@/O1.png')
        g.evaluate("tab='set';render()"); print(n,'settings',g.evaluate(chk,"[aria-label='Band noise']"))
        if n=='iphone': g.locator("[aria-label='Band noise']").scroll_into_view_if_needed(); g.screenshot(path='@TMP@/O2.png')
        g.context.close()
    b.close()
