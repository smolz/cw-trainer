import sys
from playwright.sync_api import sync_playwright
REC="""async([f,secs])=>{const c=Audio_.on(),sp=c.createScriptProcessor(1024,1,1),out=[],k=c.createGain();k.gain.value=0;const dest=Audio_.out||c.destination;const orig=AudioNode.prototype.connect;const tap=c.createGain();
 if(Audio_.out)orig.call(Audio_.out,sp);else AudioNode.prototype.connect=function(d,...a){if(d===c.destination)orig.call(this,sp);return orig.call(this,d,...a)};
 orig.call(sp,k);orig.call(k,c.destination);sp.onaudioprocess=e=>out.push(new Float32Array(e.inputBuffer.getChannelData(0)));(new Function(f))();await new Promise(r=>setTimeout(r,secs*1000));AudioNode.prototype.connect=orig;const n=out.length*1024,x=new Float32Array(n);out.forEach((b,i)=>x.set(b,i*1024));return EDGES(x,c.sampleRate)}"""
EDGES="""window.EDGES=(x,sr)=>{const w=Math.round(sr*.002),e=[];let pk=0;for(let i=0;i<x.length;i+=w){let m=0;for(let j=i;j<Math.min(i+w,x.length);j++)m=Math.max(m,Math.abs(x[j]));e.push(m);pk=Math.max(pk,m)}const r=[];let on=false,s=0;e.forEach((m,i)=>{const o=m>pk/2;if(o!==on){r.push([on?'on':'off',(i-s)*w/sr*1000]);s=i;on=o}});return r.slice(1).map(([k,v])=>[k,Math.round(v)])};0"""
WAV="""async()=>{const O=URL.createObjectURL;let b;URL.createObjectURL=x=>(b=x,O.call(URL,x));Audio_.byPlayer(Core.tokenize('PARIS PARIS'),rxTiming());URL.createObjectURL=O;const a=await b.arrayBuffer(),d=new DataView(a),sr=d.getUint32(24,true),n=(a.byteLength-44)/2,x=new Float32Array(n);for(let i=0;i<n;i++)x[i]=d.getInt16(44+i*2,true)/32768;return [sr,EDGES(x,sr)]}"""
def show(name,r,cw,eff):
    on=[v for k,v in r if k=='on']; off=[v for k,v in r if k=='off']; dit=1200/cw
    d=[v for v in on if v<2*dit]; D=[v for v in on if v>=2*dit]; e=[v for v in off if v<2*dit]; L=[v for v in off if v>=2*dit]
    a=lambda q:round(sum(q)/len(q),1) if q else None
    print(f'  {name}: dit {a(d)} dah {a(D)} inner gap {a(e)} letter/word gaps {sorted(set(L))}')
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required'])
    for f in ('@APP@/index.html',):
        g=b.new_page(); g.goto('file://'+f); g.evaluate(EDGES); print(f)
        for cw,eff in ((18,8),(18,18),(20,10)):
            g.evaluate("([c,e])=>{Object.assign(db.set,{cw:c,eff:e,vol:60})}",[cw,eff]); dit=1200/cw; ta=(60*cw-37.2*eff)/(cw*eff)
            print(f' {cw}/{eff} expected: dit {dit:.1f} dah {3*dit:.1f} letter gap {3*ta/19*1000:.0f} word gap {7*ta/19*1000:.0f}')
            show('Web Audio ',g.evaluate(REC,["Audio_.byContext(Core.tokenize('PARIS PARIS'),rxTiming())",(60/eff)*2+1]),cw,eff)
            sr,r=g.evaluate(WAV); show(f'iPhone WAV {sr}',r,cw,eff)
    b.close()
