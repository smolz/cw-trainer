from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required'])
    for n,(w,h) in {'ipad':(1106,830),'android':(1280,720),'andshort':(1280,660),'small':(1024,600),'iphone':(390,760),'ipadport':(820,1180)}.items():
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark').new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('file://@APP@/index.html')
        g.evaluate("db.set.cw=40;db.set.eff=40;tab='qso';qsoSetup={type:'rag',youRun:false};render();ACT.qstart()"); g.wait_for_function("qso.status==='Your turn'",timeout=60000); hid=g.locator('.cnow dt').count(); g.evaluate("ACT.qtip();ACT.qshow()"); g.fill('#qtype','W9XYZ'); g.keyboard.press('Enter'); g.wait_for_timeout(1500); g.evaluate("db.set.cw=20;db.set.eff=10;drawSpeed()"); g.wait_for_timeout(200); g.screenshot(path=f'@TMP@/c-{n}.png')
        r=g.evaluate("(()=>{const c=$('#codes').getBoundingClientRect(),i=stageIn.getBoundingClientRect(),p=[...document.querySelectorAll('.pad')].map(x=>x.getBoundingClientRect());return {beside:c.left>=i.right-1,below:c.top>=i.bottom-1,pads:p.every(x=>x.bottom<=innerHeight&&x.top>=0),xover:document.documentElement.scrollWidth-innerWidth+stage.scrollWidth-stage.clientWidth,now:[...document.querySelectorAll('.cnow:not(.you) dt')].map(x=>x.textContent).join(' ')}})()"); print(n.ljust(9),'codes shown while text hidden:',hid,r)
        if n=='iphone': g.evaluate("$('#codes').scrollIntoView()"); g.wait_for_timeout(100); g.screenshot(path='@TMP@/c-iphone2.png')
        if n=='ipad':
            T=lambda:g.locator('#stagein .qcw').inner_text()+' / '+g.locator('#stagein .qwpm').inner_text(); c=lambda a,v,k=1:[g.locator(f'#stagein [data-act={a}][data-v="{v}"]').click() for _ in range(k)]
            print('  start',T()); c('qcw','-1',5); print('  letters -5',T()); c('qwpm','1',5); print('  spacing +5',T()); c('qwpm','1',3); print('  spacing past letters',T()); c('qcw','1',3); print('  normal follows letters',T()); g.evaluate("qso.slow=3;drawSpeed()"); print('  QRS',T()); g.evaluate("qso.slow=0;setTheirs(18,10);drawSpeed()"); c('qcw','-1',9); print('  letters below spacing',T()); print('  lessons',g.evaluate("[S().cw,S().eff]"))
        g.evaluate("closeStage()"); print('   closed, list gone:',g.evaluate("$('#codes').hidden"))
        if n=='iphone': g.locator('[data-act=qwpmsame], .both').first.scroll_into_view_if_needed(); g.evaluate("scrollBy(0,200)"); g.screenshot(path='@TMP@/c-home.png')
    b.close()
