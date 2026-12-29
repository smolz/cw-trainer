from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for n,(w,h) in {'iphone':(393,852),'ipad':(1376,1032)}.items():
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
        sub=lambda:g.evaluate("[...view.querySelectorAll('.step')].pop().querySelector('.small').textContent"); LEN="lesson.groups.map(x=>x.length).join('')"
        g.evaluate("db.level.rx.koch=3;db.level.tx.koch=3;render()"); print(n,'empty:',sub())
        g.evaluate("(()=>{const a=(c,k,ms,ok=true)=>{for(let i=0;i<k;i++)Core.record(db.stats.rx,c,ok,'E','x',stamp(),ms)};for(const c of 'KRSUAP')a(c,6,700);a('M',6,2600);a('T',6,800);a('T',3,null,false);custom={rx:null,tx:null};render()})()")
        print(' weak step:',sub(),'| picked for own drill:',g.evaluate("[...custom.rx].join()")); g.evaluate("document.querySelector('.grid').scrollIntoView()"); g.screenshot(path=f'@TMP@/W-{n}.png'); g.evaluate("scrollTo(0,0)")
        for k in ('weak','all'): g.evaluate(f"startLesson('rx','{k}')"); print(' ',k,g.evaluate(LEN)); g.evaluate("closeStage()")
        g.evaluate("db.set.rxOne=true;startLesson('rx','weak')"); print('  weak, single letters',g.evaluate(LEN)); g.evaluate("closeStage();db.set.rxOne=false")
        g.evaluate("for(let i=0;i<6;i++)Core.record(db.stats.rx,'M',true,'M','x',stamp(),700);render()"); print(' after 6 quick answers:',sub()); g.evaluate("startLesson('rx','weak')"); print('  weak without slow ones',g.evaluate(LEN)); g.evaluate("closeStage()")
        print(' send page:',g.evaluate("tab='tx';render();[...view.querySelectorAll('.step')].pop().querySelector('.small').textContent"))
        g.evaluate("for(let i=0;i<10;i++)Core.record(db.stats.rx,'M',true,'M','x',stamp(),2600);tab='prog';render()"); g.screenshot(path=f'@TMP@/P-{n}.png')
    print('errors',errs); b.close()
