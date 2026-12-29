from playwright.sync_api import sync_playwright
CR="""()=>{const v=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim();const L=c=>{const x=document.createElement('div');x.style.color=c;document.body.append(x);const m=getComputedStyle(x).color.match(/\\d+/g).slice(0,3).map(t=>{t/=255;return t<=.03928?t/12.92:((t+.055)/1.055)**2.4});x.remove();return .2126*m[0]+.7152*m[1]+.0722*m[2]};
 const cr=(a,b)=>{const x=L(v(a)),y=L(v(b));return +((Math.max(x,y)+.05)/(Math.min(x,y)+.05)).toFixed(1)};
 return {ink:cr('--ink','--panel'),muted:cr('--muted','--panel'),accentText:cr('--brass','--bg'),onButton:cr('--on-brass','--brass-fill'),good:cr('--good','--panel'),time:cr('--time','--panel'),bad:cr('--bad','--panel')}}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); errs=[]
    for scheme in ('light','dark'):
        g=b.new_context(viewport={'width':393,'height':852},color_scheme=scheme).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
        for t in (['auto','light','dark','night','terminal','console','navy','earth','bright'] if scheme=='dark' else ['auto']):
            for a in (['gold','blue','green','red','purple'] if t in ('auto','light','dark') else ['gold']):
                g.evaluate(f"db.set.theme='{t}';db.set.accent='{a}';render()")
                r=g.evaluate(CR); low={k:v for k,v in r.items() if v<4.5}
                print(f"{scheme:5} {t:8} {a:6}", 'all >= 4.5' if not low else f"LOW {low}", '' if a!='gold' else r)
        g.context.close()
    g=b.new_context(viewport={'width':393,'height':852},color_scheme='dark').new_page(); g.goto('file://@APP@/index.html')
    for k in (90,100,115,130):
        g.evaluate(f"db.set.textSize={k};render()"); print('text size',k,'->',g.evaluate("document.documentElement.style.fontSize"))
    g.evaluate("db.set.textSize=100;tab='set';render()"); g.click('[data-act=theme][data-v=terminal]'); print('synced theme',g.evaluate("[S().theme,!!db.ts['set.theme'],'textSize' in (db.ts||{})]"),'| meta',g.evaluate("[...document.querySelectorAll('meta[name=theme-color]')].map(m=>m.content).join()"),'| accent dots disabled',g.evaluate("document.querySelector('.dot').disabled"))
    g.screenshot(path='@TMP@/TH-terminal.png',full_page=False); g.evaluate("db.set.theme='auto';render()")
    g.screenshot(path='@TMP@/TH-set.png'); print('errors',errs); b.close()
