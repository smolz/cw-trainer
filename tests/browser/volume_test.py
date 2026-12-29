# The station being copied keeps its level whatever the band conditions, nothing clips, and a clean tone stays clean
from playwright.sync_api import sync_playwright
REC="""async(ms)=>{const c=Audio_.ctx,sp=c.createScriptProcessor(4096,1,1),k=c.createGain(),o=[];k.gain.value=0;Audio_.end.connect(sp);sp.connect(k);k.connect(c.destination);sp.onaudioprocess=e=>o.push(new Float32Array(e.inputBuffer.getChannelData(0)));await new Promise(r=>setTimeout(r,ms));sp.disconnect();
 const x=new Float32Array(o.length*4096);o.forEach((b,i)=>x.set(b,i*4096));const pw=(f,a,b)=>{const w=2*Math.PI*f/c.sampleRate;let re=0,im=0;for(let i=a;i<b;i++){re+=x[i]*Math.cos(w*i);im+=x[i]*Math.sin(w*i)}return 2*Math.hypot(re,im)/(b-a)};
 let pk=0,hot=0;for(const v of x){pk=Math.max(pk,Math.abs(v));if(Math.abs(v)>.8)hot++}const a=4096,n=x.length;const med=f=>{const v=[];for(let i=a;i+4096<=n;i+=4096)v.push(pw(f,i,i+4096));v.sort((p,q)=>p-q);return v[v.length>>1]};      /* block by block, so a dropped block does no harm */
 return {tone:med(600),h3:med(1800),pk,hot:hot/n}}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]; g=b.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
    for vol in (60,100):
        got={}
        for name,x in (('clear',{}),('noise 25',{'noise':25}),('QRM heavy',{'qrm':3}),('QRN 100',{'qrn':100}),('noise 100',{'noise':100}),('everything',{'noise':100,'qrn':100,'qrm':3})):
            g.evaluate("([v,x])=>{sample=null;Audio_.others(0);Object.assign(db.set,{tone:600,noise:0,qrn:0,qrm:0,qsb:0,vol:v},x);sample={};Audio_.on();Audio_.noise();window.O=Audio_.ctx.createOscillator();O.frequency.value=600;O.connect(Audio_.out);O.start()}",[vol,x]); g.wait_for_timeout(500)
            m=g.evaluate(REC,3500); g.evaluate("O.stop();sample=null;Audio_.noise()"); got[name]=m; print(f"vol {vol} {name:11} station {m['tone']:.3f} peak {m['pk']:.2f} over .8: {m['hot']*100:.2f}%  third harmonic {m['h3']/m['tone']*100:.2f}%")
            assert m['pk']<=1.0,name
        lv=[v['tone'] for k,v in got.items() if k!='clear']; assert max(lv)/min(lv)<1.25,'station level moves: '+str(lv); assert got['clear']['h3']/got['clear']['tone']<.005
    print('errors',errs); b.close()
