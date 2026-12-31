# The rhythm readout with a paddle, for letters sent close together and far apart
from playwright.sync_api import sync_playwright
import re
bad=[]
def check(n,ok,x=''): print('pass  ' if ok else 'BROKEN',n,'' if ok else x); ok or bad.append(n)
# Keys text on a VBand-type adapter: each paddle is held until its element starts, and gaps are counted in dits
SEND="""async ([text,lg,wg])=>{const dit=1200/S().sendWpm,at=async t=>{while(performance.now()<t)await new Promise(r=>setTimeout(r,1))},k=(ev,e)=>document.dispatchEvent(new KeyboardEvent(ev,{bubbles:true,cancelable:true,code:e==='.'?'ControlLeft':'ControlRight',key:'Control',location:e==='.'?1:2}));
 let t=performance.now()+50;for(const [i,c] of [...text].entries()){if(c===' ')continue;if(i)t+=(text[i-1]===' '?wg:lg)*dit;for(const [j,e] of [...Core.MORSE[c]].entries()){if(j)t+=dit;await at(t);k('keydown',e);const d=e==='.'?dit:3*dit;await at(t+d*.5);k('keyup',e);t+=d}}}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    g=b.new_context(viewport={'width':1106,'height':830},color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html'); g.evaluate("Object.assign(db.set,{vol:0,key:'iambicA',sendWpm:25,sendEff:25})")
    num=lambda n:(lambda m:float(m[1]) if m else None)(re.search(n+r' gap ([\d.]+)×',g.inner_text('#stage')))
    def go(lg,wg): g.evaluate("closeStage();openTest()"); g.evaluate(SEND,['W9XYZ W9XYZ DE W9XYZ',lg,wg]); g.wait_for_timeout(700); print('  ',g.evaluate("test.sent.map(x=>x[0]).join('')"),re.findall(r'Rhythm:.*',g.inner_text('#stage')))
    go(3,7); check('close letters: both gaps are right, no hint',num('Letter') is not None and abs(num('Letter')-3)<.5 and num('Word') is not None and abs(num('Word')-7)<1 and 'far enough apart' not in g.inner_text('#stage'),[num('Letter'),num('Word')]); check('one line, between DE and the call',g.evaluate("[...stageIn.querySelectorAll('.sent > div')].map(x=>+x.classList.contains('wend')).join('')")=='100000')
    go(8,16); check('wide letters: still called letter gaps',num('Letter') is not None and abs(num('Letter')-8)<1 and num('Word') is not None and abs(num('Word')-16)<2,[num('Letter'),num('Word')]); check('and the page says that they are read as words','far enough apart' in g.inner_text('#stage') and g.evaluate("stageIn.querySelectorAll('.wend').length")==5 and 'read as a new word' in g.inner_text('#stage'),g.evaluate("stageIn.querySelectorAll('.wend').length")); g.screenshot(path='@TMP@/rhythm.png')
    g.evaluate("db.set.sendWpm=18;db.set.sendEff=10"); go(6.4,18); t=g.inner_text('#stage'); check('a slower spacing setting gives a range to aim for','Letter gap 6.4× a dit (aim for 3 to 9)' in t and '(aim for 7 to 22)' in t and 'far enough apart' not in t,re.findall(r'Rhythm:.*',t))
    g.evaluate("closeStage()"); check('no page had an error',not errs,errs); print(len(bad),'broken:',bad); b.close()
