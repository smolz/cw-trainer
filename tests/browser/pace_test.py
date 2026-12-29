from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); g=b.new_page(viewport={'width':1200,'height':800}); g.goto('file://@APP@/index.html')
    for eff in (18,8,4):
        r=g.evaluate("""async eff=>{Object.assign(db.set,{cw:18,eff,rxOne:true,groups:10});db.level.rx.koch=4;const log=[];const P=Audio_.play;Audio_.play=function(...a){log.push(['start',performance.now()+80]);const r=P.apply(this,a);r.then(()=>log.push(['end',performance.now()]));return r};
          startLesson('rx','all');if(lesson.phase==='intro')ACT.begin?.();const w=ms=>new Promise(r=>setTimeout(r,ms));
          for(let n=0;n<5;n++){while(lesson.phase!=='answer')await w(5);await w(300);log.push(['typed',performance.now()]);type(lesson.groups[lesson.i][0]);await w(20)}
          await w(1500);Audio_.play=P;closeStage();const o=[];for(let i=1;i<log.length;i++)if(log[i][0]==='start'&&log[i-1][0]==='typed')o.push(Math.round(log[i][1]-log[i-1][1]));return o}""",eff)
        print(f'single letters, 18/{eff}: from a right answer to the next letter (ms):',r)
    b.close()
