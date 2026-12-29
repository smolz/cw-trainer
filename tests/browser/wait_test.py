import json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    for label,stored in [('new user',None),('old default, untouched',{'set':{'missWait':5},'ts':{}}),('chose 5 by hand',{'set':{'missWait':5},'ts':{'set.missWait':123}}),('chose 8',{'set':{'missWait':8},'ts':{'set.missWait':123}})]:
        c=b.new_context(); 
        if stored: c.add_init_script("localStorage.setItem('cwtrainer.v1',"+json.dumps(json.dumps(stored))+")")
        g=c.new_page(); g.goto('file://@APP@/index.html'); print(label,'->',g.evaluate("S().missWait")); c.close()
    b.close()
