from playwright.sync_api import sync_playwright
import functools,http.server,threading      # over HTTP, because Chrome sometimes gives a page opened as a file another storage after a reload
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
_s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='@APP@')); threading.Thread(target=_s.serve_forever,daemon=True).start(); U=f'http://localhost:{_s.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for n,(w,h) in {'iphone':(393,852),'small':(320,568),'ipad':(1376,1032)}.items():
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto(U+'index.html')
        g.evaluate("db.set.rxOne=true;db.set.eff=20;custom.rx=new Set(['K']);render()")
        M="JSON.stringify((db.stats.rx.K?.m||[]).map(e=>e[1]))"
        if n=='iphone':
            g.evaluate("startLesson('rx','custom')")
            ans=lambda:g.wait_for_function("lesson.phase==='answer'",timeout=20000)
            nxt=lambda i:g.wait_for_function(f"lesson.i==={i}&&lesson.phase!=='review'",timeout=20000)
            for i,ms in enumerate((300,800,1500)):
                nxt(i); ans(); g.evaluate(f"new Promise(r=>setTimeout(()=>{{type('K');r()}},{ms}))"); print('waited',ms,'->',g.evaluate(M))
            nxt(3); g.wait_for_function("Audio_.cur&&Audio_.ctx.currentTime>Audio_.cur.t0+.05"); g.keyboard.press('k'); nxt(4); print('typed during sound ->',g.evaluate(M))
            ans(); g.click('[data-act=replay]'); ans(); g.evaluate("type('K')"); nxt(5); print('with Play again ->',g.evaluate(M))
            ans(); g.evaluate("hint();type('K')"); g.wait_for_timeout(100); print('Show code: not timed ->',g.evaluate(M)); g.evaluate("ACT.next()"); 
            nxt(6); ans(); g.click('[data-act=lstop]'); g.click('[data-act=lstay]'); g.evaluate("type('K')"); nxt(7); print('Stop, Keep going: not timed ->',g.evaluate(M))
            ans(); g.evaluate("type('M')"); g.wait_for_timeout(100); print('wrong: not timed ->',g.evaluate(M)); g.evaluate("ACT.next()"); nxt(8); ans(); g.evaluate("soundLost()"); g.evaluate("type('K')"); g.wait_for_timeout(100); print('sound lost: not timed ->',g.evaluate(M))
            g.evaluate("closeStage()"); g.reload(); g.wait_for_function("!leaving"); print('kept after reload',g.evaluate(M))
            g.evaluate("db.set.rxOne=false;startLesson('rx','custom');lesson.i=0;lesson.groups[0]=['K','K'];nextGroup()"); ans(); g.evaluate("type('K');type('K')"); g.wait_for_timeout(100); print('group: not timed ->',g.evaluate(M)); g.evaluate("closeStage()")
        g.evaluate("Core.ALL.forEach((c,i)=>{for(let j=0;j<(i%5?20:2);j++)Core.record(db.stats.rx,c,Math.random()<.93,'E','x',stamp(),300+i*60+j*20);if(i<9)for(let j=0;j<4;j++)Core.record(db.stats.tx,c,true,c,'x',stamp())});tab='prog';render()")
        print(n,'cells wrap/overflow',g.evaluate("[document.documentElement.scrollWidth-innerWidth,[...view.querySelectorAll('.cell')].filter(c=>c.scrollWidth>c.clientWidth).length]")); g.screenshot(path=f'@TMP@/P-{n}.png')
    print('errors',errs); b.close()
