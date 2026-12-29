from playwright.sync_api import sync_playwright
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.3 Mobile/15E148 Safari/604.1'
STUB="""window.L=[];const o={};let v0='auto';Object.defineProperty(o,'type',{set(v){v0=v;L.push(v)},get(){return v0}});Object.defineProperty(navigator,'audioSession',{value:o});
const A=window.AudioContext;window.AudioContext=function(...a){L.push('context');return new A(...a)};let H=false;Object.defineProperty(document,'hidden',{get:()=>H});window.PL=[];const pp=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){PL.push(this.loop?'clip':'tone');return pp.call(this)};window.hide=x=>{H=x;document.dispatchEvent(new Event('visibilitychange'))};"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=user-gesture-required']); errs=[]
    for ua in (UA,None):
        c=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,**({'user_agent':ua} if ua else {})); g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.add_init_script(STUB); g.goto('file://@APP@/index.html')
        I=lambda t:print(' ',t,'|',g.evaluate("soundInfo()"),'|',g.evaluate("L.splice(0).join()+' '+PL.splice(0).join()"))
        print('iPhone' if ua else 'other'); I('opened'); g.tap('[data-kind=new]'); g.wait_for_timeout(300); g.locator('[data-act=hear]').first.tap(); g.wait_for_timeout(300); I('Hear it')
        for k in range(3):
            g.evaluate("hide(true)"); g.wait_for_timeout(100); I('away'); g.evaluate("hide(false)"); g.wait_for_timeout(100); g.locator('[data-act=hear]').first.tap(); g.wait_for_timeout(300); I('back, Hear it'); print('    tone playing',g.evaluate("!!Audio_.cur&&Audio_.ctx.state"))
        g.evaluate("Mute.pause()"); g.touchscreen.tap(200,800-560); g.wait_for_timeout(200); I('stopped from Control Center, then a tap')
        g.evaluate("closeStage()"); g.tap('nav [data-v=help]') if g.locator('nav [data-v=help]').count() else g.evaluate("tab='help';helpAt='trouble';render()"); g.screenshot(path='@TMP@/H.png'); print('  in Help:',g.evaluate("$('#sndinfo')?.textContent"))
    print('errors',errs); b.close()
