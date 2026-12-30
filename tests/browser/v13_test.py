# Browser checks for 1.3.0 features: confused-pair contrast drill, sending words,
# speed ladder, pitch variation, hands-free head copy, human fist, remappable keys,
# fist readout, and unknown top-level sync key preservation.
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', args=['--autoplay-policy=no-user-gesture-required'])
    errs = []
    g = b.new_context(viewport={'width': 430, 'height': 852}, has_touch=True, is_mobile=True, color_scheme='dark').new_page()
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.goto('file://@APP@/index.html')

    # 1. Confused pairs button on Progress + dedicated contrast drill
    g.evaluate("""
      for (let i = 0; i < 4; i++) Core.record(db.stats.rx, 'H', false, '5', db.dev, stamp());
      for (let i = 0; i < 3; i++) Core.record(db.stats.rx, 'B', false, '6', db.dev, stamp());
      save(); tab = 'prog'; render();
    """)
    assert g.locator('[data-act=lesson][data-kind=conf][data-dir=rx]').count() == 1
    g.click('[data-act=lesson][data-kind=conf][data-dir=rx]')
    ok_conf = g.evaluate("lesson.kind === 'conf' && lesson.groups.every(grp => { const u = [...new Set(grp)].sort().join(''); return u === '5H' || u === '6B'; })")
    assert ok_conf, 'confused pair groups must contrast one pair at a time'
    g.evaluate("closeStage()")
    print('confused pairs drill ok')

    # 2. Sending words & exchanges on Send tab
    g.click('nav [data-v=tx]')
    assert g.locator('[data-act=lesson][data-dir=tx][data-kind=words]').count() == 1
    g.evaluate("db.set.wordLearned = false; db.set.wordKind = 'abbr'; render()")
    g.click('[data-act=lesson][data-dir=tx][data-kind=words]')
    assert g.evaluate("lesson.dir === 'tx' && lesson.kind === 'words' && !lesson.head && lesson.parts.length > 0")
    g.evaluate("closeStage()")
    print('sending words ok')

    # 3. Speed ladder on Call signs + Vary pitch
    g.evaluate("Object.assign(db.set, {cw: 18, eff: 18, rxLadder: true, rxPitchVar: true, groups: 5, missWait: 0}); startLesson('rx', 'calls')")
    assert g.evaluate("lesson.ladder && lesson.curCw === 18 && lesson.peak === 18")
    g.evaluate("lesson.phase = 'answer'; lesson.typed = lesson.groups[0].slice(); score()")
    assert g.evaluate("lesson.curCw === 18 && lesson.streak === 1")
    g.evaluate("lesson.i = 1; nextGroup(); lesson.phase = 'answer'; lesson.typed = lesson.groups[1].slice(); score()")
    assert g.evaluate("lesson.curCw === 19 && lesson.peak === 19 && db.set.cw === 18")
    g.evaluate("lesson.i = 2; nextGroup(); lesson.phase = 'answer'; lesson.typed = ['_']; score()")
    assert g.evaluate("lesson.curCw === 18 && lesson.peak === 19")
    g.evaluate("lesson.i = lesson.groups.length; finish()")
    assert g.evaluate("db.best.rx.ladder.calls.peak === 19 && goodDoc(toDoc())")
    g.evaluate("closeStage()")
    print('speed ladder + pitch var ok')

    # 4. Hands-free Head Copy pause/resume
    g.evaluate("Object.assign(db.set, {wordHead: true, headAuto: 1, headSpeak: false, wordLearned: false, wordKind: 'abbr'}); startLesson('rx', 'words')")
    g.wait_for_function("lesson.phase === 'review'", timeout=15000)
    g.click('[data-act=headpause]')
    assert g.evaluate("lesson.paused === true")
    g.evaluate("closeStage()")
    print('hands-free head copy ok')

    # 5. Human fist in Band Conditions
    g.click('nav [data-v=set]')
    g.click('[data-act=band][data-k=fist][data-v="2"]')
    assert g.evaluate("db.set.fist === 2 && bandWords().includes('straight key')")
    print('human fist ok')

    # 6. Remappable keyboard keys (Z/X and Custom) + input safety
    g.click('[data-act=keybind][data-v=zx]')
    assert g.evaluate("sideOf({code: 'KeyZ', key: 'z'}) === 'L' && sideOf({code: 'KeyX', key: 'x'}) === 'R' && sideOf({code: 'ControlLeft', key: 'Control'}) === 'L'")
    g.click('[data-act=keybind][data-v=custom]')
    g.click('[data-act=bindkey][data-v=L]')
    g.keyboard.press('KeyJ')
    assert g.evaluate("db.set.keyL === 'KeyJ' && sideOf({code: 'KeyJ', key: 'j'}) === 'L'")
    print('remappable keys ok')

    # 7. Fist readout in Free sending
    g.evaluate("db.set.key = 'straight'; openFree(); let t = 0; for (const [e, d, sep] of [['.',60,'wd'],['-',180,'el'],['.',60,'ch'],['-',180,'el'],['.',60,'ch'],['-',180,'el']]) { free.elms.push({e, t, d, sep}); t += d + (sep === 'el' ? 60 : 180); } drawFree()")
    assert 'Fist:' in g.inner_text('#stagein')
    g.evaluate("closeStage()")
    print('fist readout ok')

    # 8. Unknown top-level sync key preservation (1.4 forward-compat)
    ok_sync = g.evaluate("""(() => {
      const rem1 = {...toDoc(), futureDays: {'2026-12-30': [300, 100, 2]}};
      if (!goodDoc(rem1)) return false;
      fromDoc(Core.mergeDoc(toDoc(rem1), rem1));
      if (!toDoc().futureDays || toDoc().futureDays['2026-12-30'][0] !== 300) return false;
      const rem2 = {...toDoc(), futureDays: {'2026-12-30': [600, 200, 4]}};
      fromDoc(Core.mergeDoc(toDoc(rem2), rem2));
      return toDoc().futureDays['2026-12-30'][0] === 600;
    })()""")
    assert ok_sync, 'unknown top-level sync keys must round-trip and accept newer server values'
    print('unknown top-level sync preservation ok')

    print('errors', errs)
    b.close()
