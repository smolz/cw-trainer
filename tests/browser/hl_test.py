from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); g=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True).new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
    g.goto('file://@APP@/index.html'); g.click('nav [data-v=qso]'); print('home speed',g.locator('.qwpm').last.inner_text()); g.screenshot(path='@TMP@/h0.png')
    for _ in range(5): g.locator('[data-act=qwpm][data-v="1"]').last.click()
    print('home after +5',g.locator('.qwpm').last.inner_text(),'| lesson speed untouched',g.evaluate("[db.set.cw,db.set.eff]")); g.click('[data-act=qstart]'); g.wait_for_timeout(500)
    print('hidden: any highlight?',g.evaluate("!!document.querySelector('.now')")); g.click('[data-act=qshow]')
    # sample the highlight against the audio schedule
    r=g.evaluate("""async()=>{const h=Audio_.cur,toks=Core.tokenize(qso.air[0].t).flat();let seen=[],err=0;const L=()=>Audio_.ctx.currentTime-(Audio_.ctx.outputLatency||0)-h.t0;let last=-2;while(Audio_.cur===h){await new Promise(r=>requestAnimationFrame(r));const n=document.querySelectorAll('.now');if(n.length>1)err=99;const i=n.length?+n[0].dataset.i:-1;if(i!==last&&i>=0&&last>=-1&&seen.length){seen.push(n[0].textContent);err=Math.max(err,Math.abs(L()-h.starts[i]))}else if(i>=0&&!seen.length)seen.push(n[0].textContent);last=i;}
      await new Promise(r=>setTimeout(r,80));return {said:toks.join(''),seen:seen.join(''),worst_ms:Math.round(err*1000),after:document.querySelectorAll('.now').length,total:h.starts.length}}"""); print(r)
    g.fill('#qtype','W9XYZ'); g.keyboard.press('Enter'); g.wait_for_timeout(2600); g.screenshot(path='@TMP@/h1.png'); print('paddles on screen',g.evaluate("[...document.querySelectorAll('.pad')].every(p=>{const r=p.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight})"));print('overflow',g.evaluate("[stage.scrollHeight-stage.clientHeight,document.documentElement.scrollWidth-innerWidth]"))
    # hide and show mid-transmission
    g.click('[data-act=qshow]'); g.click('[data-act=qshow]'); g.wait_for_timeout(50); print('still following after hide/show',g.evaluate("document.querySelectorAll('.now').length"))
    g.wait_for_function("qso.status==='Your turn'",timeout=60000); g.locator('[data-act=qwpm][data-v="-1"]').last.click(); print('in QSO -1',g.locator('.qwpm').last.inner_text())
    dur=lambda:g.evaluate("(async()=>{const h=Audio_.cur;return h?h.starts[1]:null})()")
    g.fill('#qtype','QRS'); g.keyboard.press('Enter'); g.wait_for_timeout(1000); print('after QRS',g.locator('.qwpm').last.inner_text())
    g.evaluate("setTheirs(30,30);drawSpeed()"); g.wait_for_function("qso.status==='Your turn'",timeout=90000); g.fill('#qtype','AGN'); g.keyboard.press('Enter'); g.wait_for_timeout(900); print('30 wpm: dit ms',g.evaluate("(()=>{const {c,w}=theirs();return Math.round(Core.timing(c,w).dit*1000)})()"),'gap between first two chars s',round(dur(),2))
    g.evaluate('closeStage()'); print(g.inner_text('[data-act=qwpmsame]')); g.locator('[data-act=qwpmsame]').scroll_into_view_if_needed(); g.evaluate('scrollBy(0,120)'); g.screenshot(path='@TMP@/sp.png'); g.click('[data-act=qwpmsame]'); print('back to lesson speed',g.locator('.qwpm').last.inner_text(),g.evaluate("db.set.qsoWpm")); print('errors',errs); b.close()
