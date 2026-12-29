from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=user-gesture-required']); errs=[]; g=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True).new_page(); g.on('pageerror',lambda e:errs.append(str(e)))
    g.goto('file://@APP@/index.html')
    # sound content: compare the WAV with the intended schedule
    print('wav',g.evaluate("""async()=>{const urls=[];const o=URL.createObjectURL;URL.createObjectURL=b=>{urls.push(b);return o.call(URL,b)};db.set.vol=100;const p=Audio_.byPlayer([['K','M']],Core.timing(20,10));const buf=await urls.at(-1).arrayBuffer();Audio_.stop();
      const d=new Int16Array(buf,44),R=22050,on=[];let s=-1,last=0,peak=0;for(let i=0;i<d.length;i++){peak=Math.max(peak,Math.abs(d[i]));if(Math.abs(d[i])>50){if(s<0)s=i;last=i}else if(s>=0&&i-last>200){on.push([s/R-.05,(last-s)/R]);s=-1}}
      const e=Core.schedule([['K','M']],Core.timing(20,10)).events;return {marks:on.length,want:e.length,worstStartMs:Math.max(...e.map((x,i)=>Math.abs(x.t-on[i][0])*1000)).toFixed(1),worstLenMs:Math.max(...e.map((x,i)=>Math.abs(x.d-on[i][1])*1000)).toFixed(1),peak:(peak/32767).toFixed(2)}}"""))
    g.evaluate("db.level.rx.koch=4;db.set.vol=60;db.set.eff=20;render()")
    g.locator('[data-kind=all]').tap(); g.wait_for_timeout(150)
    for k in range(4):
        g.wait_for_function(f"lesson.i==={k}&&lesson.phase==='answer'",timeout=20000); print('group',k,'played by',g.evaluate("Audio_.note||'media player'"),'| blocked:',g.evaluate("Mute.note||'no'")); g.evaluate("lesson.groups[lesson.i].forEach(type)")
    g.wait_for_function("lesson.i===4&&Audio_.cur",timeout=20000); g.evaluate("for(let i=0;i<5;i++)ACT.replay()"); g.wait_for_timeout(300); print('five quick replays: still playing',g.evaluate("!!Audio_.cur&&!lost"))
    g.evaluate("Audio_.tone.pause()"); g.wait_for_timeout(150); print('stopped by the phone:',g.evaluate("!!lost"),g.inner_text('.lesson [role=status]')); g.touchscreen.tap(200,330); g.wait_for_timeout(400); print('after a tap: playing',g.evaluate("!!Audio_.cur&&!lost"))
    g.wait_for_function("lesson.phase==='answer'",timeout=20000); g.evaluate("closeStage()")
    g.evaluate("HTMLMediaElement.prototype.play=function(){return Promise.reject(new DOMException('x','NotAllowedError'))};startLesson('rx','all')"); g.wait_for_function("lesson.phase==='answer'",timeout=20000); print('player refused:',g.evaluate("Audio_.note"),'- drill went on'); g.evaluate("closeStage()")
    g.evaluate("HTMLMediaElement.prototype.play=function(){return new Promise(()=>{})};startLesson('rx','all')"); g.wait_for_function("lesson.phase==='answer'",timeout=20000); print('player hung:',g.evaluate("Audio_.note"),'- drill went on')
    print('errors',errs); b.close()
