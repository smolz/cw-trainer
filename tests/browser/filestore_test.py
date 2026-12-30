# A copy opened as a file: Chrome now and then shows it an empty storage, and the right one after a reload. Here that is done on purpose.
import sys
from playwright.sync_api import sync_playwright
bad=[]
def check(n,ok,note=''):
    print('pass  ' if ok else 'BROKEN',n,'' if ok else note)
    if not ok: bad.append(n)
# Counts page loads in window.name (the blank page of a new tab is the first), and hides the storage for the loads listed
HIDE="{const n=+(window.name||0)+1;window.name=String(n);if([%s].includes(n)){const g=Storage.prototype.getItem;Storage.prototype.getItem=function(k){return k==='cwtrainer.v1'?null:g.call(this,k)}}}"
def ready(g):
    for _ in range(300):
        try:
            if g.evaluate("document.readyState==='complete'&&typeof db==='object'&&!history.state?.cwTry"): return g.evaluate("[db.set.number,+window.name]")
        except Exception: pass
        g.wait_for_timeout(10)
    return 'never ready'
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); errs=[]
    for name,hidden,want in (('nothing hidden','99',['KEPT',2]),('empty once','2',['KEPT',3]),('empty three times','2,3,4',['KEPT',5])):
        c=b.new_context(); c.add_init_script(HIDE%hidden); c.add_init_script("if(!localStorage['cwtrainer.v1'])localStorage['cwtrainer.v1']=JSON.stringify({set:{number:'KEPT'}})"); g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html'); r=ready(g); check(name,r==want,r); c.close()
    c=b.new_context(); c.add_init_script(HIDE%'99'); g=c.new_page(); g.goto('file://@APP@/index.html'); r=ready(g); print('   first use: loads',r); check('a first use still opens',r==['',5],r); g.evaluate("db.set.number='X';save()"); g.reload(); r=ready(g); check('and what it saves is there',r[0]=='X',r); c.close()
    print('errors',errs); b.close()
print(len(bad),'broken:',bad); sys.exit(bool(bad))
