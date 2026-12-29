from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); g=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True).new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
    g.goto('file://@APP@/index.html'); g.evaluate("db.set.cw=40;db.set.eff=40;tab='qso';render()"); H=lambda:g.inner_text('#qhint')
    for kind,run in (('pota',False),('bkg',True),('rag',False)):
        g.evaluate("([k,r])=>{qsoSetup={type:k,youRun:r};ACT.qstart()}",[kind,run]); print('---',kind,run)
        if not g.locator('#qhint').count(): g.click('[data-act=qtip]')
        for n in range(9):
            g.wait_for_function("qso.e.done||qso.status==='Your turn'||/^(Call CQ|No )/.test(qso.status)",timeout=60000); h=H(); print('  ',g.evaluate("qso.status")[:34].ljust(34),'|',h)
            if g.evaluate("qso.e.done") and g.evaluate("!Audio_.cur"): break
            g.fill('#qtype',h); g.keyboard.press('Enter'); g.wait_for_timeout(150); w=H(); g.wait_for_timeout(900)
            if n==0: print('   while they send:',w); g.screenshot(path='@TMP@/tip.png') if kind=='pota' else None
    print('paddles visible',g.evaluate("[...document.querySelectorAll('.pad')].every(p=>p.getBoundingClientRect().bottom<=innerHeight)")); g.click('[data-act=qtip]'); print('off:',g.locator('#qhint').count(),g.inner_text('[data-act=qtip]')); print('errors',errs); b.close()
