from playwright.sync_api import sync_playwright
from PIL import Image
S={'ipad13':(1600,1200),'ipad13std':(1376,1008),'ipad13port':(1200,1600),'legion':(1280,752),'legionbig':(1024,600),'legionmid':(1138,660),'iphone':(390,760),'mac':(1440,820)}
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for n,(w,h) in S.items():
        g=b.new_context(viewport={'width':w,'height':h},has_touch=n!='mac',is_mobile=n!='mac',color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html'); g.evaluate("db.level.rx.koch=21;db.level.tx.koch=21;save();render()"); out=[]; shots=[]
        def rep(k,sel):
            g.wait_for_timeout(250); r=g.evaluate("s=>{const e=document.querySelector(s),x=e&&e.getBoundingClientRect();return [document.documentElement.style.fontSize,x?Math.round(x.width)+'x'+Math.round(x.height):'-',stage.hidden?0:stage.scrollHeight-stage.clientHeight,document.documentElement.scrollWidth-innerWidth]}",sel); out.append(f'{k} {r}'); f=f'@TMP@/B-{n}-{k}.png'; g.screenshot(path=f); shots.append(f)
        rep('home','[data-act=lesson]'); g.evaluate("scrollTo(0,150)"); g.wait_for_timeout(60)
        g.evaluate("startLesson('rx','all');lesson.i=20;lesson.groups[20]=['K','M','R','5','BT'];nextGroup()"); g.wait_for_timeout(500); g.evaluate("hint()"); rep('rx','.key'); hid=g.evaluate("getComputedStyle(document.querySelector('main')).display"); g.evaluate("closeStage()"); g.wait_for_timeout(60); y=g.evaluate("scrollY")
        g.evaluate("startLesson('tx','all');lesson.i=20;nextGroup()"); rep('tx','.pad'); g.evaluate("closeStage()"); g.evaluate("openTest()"); rep('test','.lamp'); g.evaluate("closeStage()")
        g.evaluate("tab='qso';qsoSetup={type:'bkg',youRun:false};render();ACT.qstart();ACT.qshow();ACT.qtip()"); g.fill('#qtype','W9XYZ'); g.keyboard.press('Enter'); g.wait_for_timeout(1400); g.evaluate('document.activeElement.blur();fit()'); rep('qso','.pad'); vis=g.evaluate("[...document.querySelectorAll('.pad')].every(p=>p.getBoundingClientRect().bottom<=innerHeight)"); g.evaluate("closeStage()")
        print(n,w,h,'| page behind:',hid,'| back at',y,'| QSO pads visible',vis); [print('    ',x) for x in out]
    print('errors',errs); b.close()
