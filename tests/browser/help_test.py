from playwright.sync_api import sync_playwright
import subprocess,shutil,re
shutil.rmtree('@TMP@/cwrun',ignore_errors=True); shutil.copytree('@APP@','@TMP@/cwrun'); __import__('os').makedirs('@TMP@/cwrun/data',exist_ok=True); open('@TMP@/cwrun/data/sync-code.txt','w').write('test-code-1234567'); srv=subprocess.Popen(['python3','@TMP@/cwrun/server.py'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); srv.stdout.readline(); code='test-code-1234567'
OLD="localStorage['cwtrainer.v1']=localStorage['cwtrainer.v1']||JSON.stringify({dev:'olddevice',set:{call:'W9XYZ',name:'SAM',state:'OR',qth:'SALEM',section:'OR',syncCode:'%s'}})"%code
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    def pg(init=None,**k):
        c=b.new_context(accept_downloads=True,color_scheme='dark',**k); 
        if init: c.add_init_script(init)
        g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('http://localhost:8075/'); g.wait_for_timeout(300); return g
    g=pg(viewport={'width':390,'height':760},has_touch=True,is_mobile=True)
    print('new person: call',repr(g.evaluate("db.set.call")),'name',repr(g.evaluate("db.set.name"))); g.click('nav [data-v=qso]'); print(' QSO start disabled:',g.locator('[data-act=qstart]').is_disabled()); g.screenshot(path='@TMP@/H-first.png'); g.click('[data-to=station]'); g.wait_for_timeout(100); print(' station fields in view:',g.evaluate("(()=>{const y=$('#station').getBoundingClientRect().top;return y>=-5&&y<400})()"))
    for k,v in (('call','w1aw'),('name','Hiram'),('state','CT')): g.fill('#s-'+k,v)
    g.click('nav [data-v=qso]'); print(' after filling in, start enabled:',not g.locator('[data-act=qstart]').is_disabled())
    for t,to in (('rx','rx'),('tx','tx'),('qso','qso'),('prog','progress'),('set','start')):
        g.click(f'nav [data-v={t}]'); g.click('main [data-v=help]'); g.wait_for_timeout(80); r=g.evaluate("[...document.querySelectorAll('.help[open]')].map(d=>d.id+' at '+Math.round(d.getBoundingClientRect().top))"); bk=g.evaluate("document.querySelector('main .btn').dataset.v"); ov=g.evaluate("document.documentElement.scrollWidth-innerWidth"); print(' help from',t,'opens',r,'| back to',bk,'| sideways overflow',ov)
        if t=='rx': g.screenshot(path='@TMP@/H-rx.png')
    g.evaluate("document.querySelectorAll('.help').forEach(d=>d.open=true)"); g.wait_for_timeout(100); print(' all open: overflow',g.evaluate("document.documentElement.scrollWidth-innerWidth"),'| sections',g.locator('.help').count(),'| words',len(g.inner_text('main').split()))
    with g.expect_download() as d: g.click('[data-act=savecopy]')
    f='@TMP@/copy.html'; d.value.save_as(f); t=open(f).read(); print(' shared copy:',d.value.suggested_filename,len(t),'| same as app',t==open('@APP@/index.html').read(),'| holds W1AW/W9XYZ/code:',[x in t for x in ('W1AW','W9XYZ',code)])
    q=b.new_context().new_page(); q.on('pageerror',lambda e:errs.append('copy '+str(e))); q.goto('file://'+f); print(' copy opens fresh:',repr(q.evaluate("db.set.call")),'| help works',(q.click('main [data-v=help]'),q.locator('.help').count())[1]); q.evaluate("$('#h-share').open=true"); q.click('[data-act=savecopy]'); q.wait_for_timeout(200); print(' save from a file copy says:',q.inner_text('#copystat'))
    # someone already using it keeps their details, and they now reach a brand new device
    o=pg(OLD); o.evaluate("sync()"); o.wait_for_timeout(500); print('existing device keeps',o.evaluate("[db.set.call,db.set.name,db.set.qth]")); n=pg(); n.evaluate("c=>{db.set.syncCode=c;save();return sync()}",code); n.wait_for_timeout(300); print('new device gets',n.evaluate("[db.set.call,db.set.name,db.set.qth]"),n.evaluate("syncMsg")[:9])
    w=pg(viewport={'width':1600,'height':1200},has_touch=True,is_mobile=True); w.click('nav [data-v=tx]'); w.click('main [data-v=help]'); w.wait_for_timeout(100); w.screenshot(path='@TMP@/H-ipad.png'); print('errors',errs); b.close()
srv.kill()
