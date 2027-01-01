const fs = require('fs'), assert = require('assert');
const html = fs.readFileSync(require('path').join(__dirname, '..', 'index.html'), 'utf8');
const m = {exports: {}}; new Function('module', html.match(/<script id="core">([\s\S]*?)<\/script>/)[1])(m); const C = m.exports;
let seed = 7; const rng = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
let n = 0; const T = (name, f) => { f(); n++; console.log('ok', name); };

T('orders have no duplicates and all characters have code', () => { for (const k in C.ORDERS) { const l = C.learned(k, 99); assert.equal(new Set(l).size, l.length); l.forEach(c => assert(C.MORSE[c], c)); console.log('  ', k, l.length, C.ORDERS[k].levels.map(x => x.join('')).join(' ')); }
  assert.equal(new Set(Object.values(C.MORSE)).size, Object.keys(C.MORSE).length); });
T('PARIS = 50 dits; Farnsworth PARIS x eff wpm = 60 s', () => { const w = [[...'PARIS']]; for (const [c, e] of [[20, 20], [20, 10], [25, 5], [13, 13]]) { const t = C.timing(c, e); const s = C.schedule(w, t).total + t.wordGap; assert(Math.abs(s * e - 60) < 1e-6, `${c}/${e} ${s * e}`); } });
T('ramp', () => { const p = C.rampPlan(25, 5, true, rng); console.log('  ', p.join(' ')); assert.deepEqual(p.slice(0, 15), [1,1,1,2,2,2,3,3,3,4,4,4,5,5,5]); assert(p.every(x => x >= 1 && x <= 5)); const q = C.rampPlan(25, 5, false, rng); assert.equal(q[24], 5); assert(C.rampPlan(10, 1, true, rng).every(x => x === 1)); });
T('align: dropped character marks only itself', () => { const a = C.align([...'KMRSU'], [...'KMSU']); assert.equal(a.res.filter(r => !r.ok).length, 1); assert.equal(a.res[2].got, null); assert.equal(C.align([...'KM'], [...'KXM']).extra, 1); });
T('weak list and weak lesson mix', () => { const s = {}; for (let i = 0; i < 10; i++) { C.record(s, 'K', true, 'K'); C.record(s, 'M', i % 2 === 0, 'O'); C.record(s, 'R', i > 0, 'S'); C.record(s, 'S', i > 3, 'R'); }
  assert.deepEqual(C.weak(s, ['K', 'M', 'R', 'S']), ['M', 'S']); const g = C.makeGroups(Array(400).fill(5), C.lessonBags('weak', 'koch', 1, s), rng).flat(); const f = c => g.filter(x => x === c).length / g.length; console.log('   M', f('M'), 'S', f('S'), 'R', f('R'), 'K', f('K')); assert(f('M') + f('S') > .6);
  // every pool size and number of weak characters: never over about 70%, and never less often than the others
  for (const lv of [0, 1, 2, 4, 8, 21]) { const pool = C.learned('koch', lv); for (const n of [1, 2, 3, 5]) { if (n >= pool.length) continue; const W = pool.slice(0, n), st = {}; for (const c of W) for (let i = 0; i < 10; i++) C.record(st, c, false, null); const b = C.lessonBags('weak', 'koch', lv, st), sum = b.filter(x => x.chars.length).reduce((t, x) => t + x.p, 0), each = b[0].p / sum / n, rest = b[2].p / sum / b[2].chars.length; assert(n > 2 || pool.length < 6 || b[0].p / sum <= .56, lv + ' ' + n); assert(b.every(x => x.p >= 0)); assert(each > rest * 1.5, `lv ${lv} n ${n}: ${each} ${rest}`); } } });

// Keyer with a simulated clock
function rig(cfg) { let now = 0, id = 1; const q = new Map(), out = [], el = []; const io = {now: () => now, timer: (f, ms) => { q.set(id, {f, at: now + Math.max(0, ms)}); return id++; }, clear: i => q.delete(i), element: (e, at, d) => el.push([e, at, d]), tone: () => {}, char: c => out.push(c), word: () => out.push(' ')};
  const k = new C.Keyer(io, cfg); const run = to => { for (;;) { let b = null; for (const [i, x] of q) if (x.at <= to && (!b || x.at < b[1].at)) b = [i, x]; if (!b) break; q.delete(b[0]); now = b[1].at; b[1].f(); } now = to; }; return {k, run, out, el}; }
const cfg = (type, wpm = 20) => ({type, wpm, charGapDits: 2, wordGapDits: 5});   // dit = 60 ms
T('iambic A squeeze released in 3rd element gives R', () => { const r = rig(cfg('iambicA')); r.k.press('.'); r.run(10); r.k.press('-'); r.run(400); r.k.release('.'); r.k.release('-'); r.run(2000); assert.equal(r.out[0], 'R'); });
T('iambic B adds one opposite element', () => { const r = rig(cfg('iambicB')); r.k.press('.'); r.run(10); r.k.press('-'); r.run(400); r.k.release('.'); r.k.release('-'); r.run(2000); assert.equal(r.el.map(e => e[0]).join(''), '.-.-'); });
T('Ultimatic: a squeeze repeats the last paddle, then goes back to the one still held', () => {
  const go = ev => { const r = rig(cfg('ultimatic')); for (const [t, f, e] of ev) { r.run(t); r.k[f](e); } r.run(4000); return r.el.map(e => e[0]).join(''); };      // dit = 60 ms: a dit and its gap take 120, a dah 240
  assert.equal(go([[0, 'press', '.'], [150, 'press', '-'], [500, 'release', '-'], [980, 'release', '.']]), '..--...');
  assert.equal(go([[0, 'press', '-'], [100, 'press', '.'], [500, 'release', '.'], [700, 'release', '-']]), '-...-');
  assert.equal(go([[0, 'press', '-'], [50, 'release', '-'], [100, 'press', '.'], [130, 'release', '.']]), '-.');      // a tap during an element is remembered
  assert.equal(go([[0, 'press', '.'], [300, 'release', '.']]), '...'); assert.equal(go([[0, 'press', '-'], [30, 'release', '-']]), '-');
  assert.equal(go([[0, 'press', '-'], [100, 'press', '.'], [300, 'release', '-'], [308, 'press', '-'], [600, 'release', '.'], [600, 'release', '-']]), '-....');      // chatter on the held paddle is not a new press
});
T('My station: only phrases it has the details for, all sendable', () => {
  assert.deepEqual(C.stationPhrases({}), []); assert.deepEqual(C.stationPhrases({name: 'SAM'}), []); assert.equal(C.stationPhrases({call: 'w9xyz'}).length, 5);
  const me = {call: 'W9XYZ', name: 'Sam', state: 'OR', qth: 'Mt. Hood', class: '1D', section: 'OR', number: '123T', bkg: '45', park: 'US-1234', cwtNum: '1842'}, all = C.stationPhrases(me);
  assert(all.includes('POTA US 1234 US 1234') && all.includes('SAM 1842') && all.includes('QTH MT. HOOD OR') && all.includes('EN EN UR 599 OR BKG 45'), all.join('|'));
  for (const t of all) assert.equal(C.tokenize(t).map(w => w.join('')).join(' '), t); assert(!all.some(t => /undefined|null|  /.test(t)));
  assert.equal(C.makeWords('station', 20, null, rng, {call: 'W9XYZ'}).length, 20); assert.deepEqual(C.makeWords('station', 5, new Set('KM'), rng, me), []); assert.deepEqual(C.makeWords('station', 5, null, rng, {}), []);
});
T('numbers: every kind can be sent, and only digits are ever cut', () => {
  const seen = new Set();
  for (const kind of Object.keys(C.NUMSETS)) for (const cut of [false, true]) for (const x of C.makeNumbers(kind, cut, 400, rng)) {
    assert.equal(x.text.length, x.means.length); assert.equal(C.tokenize(x.text).map(w => w.join('')).join(' '), x.text); if (!cut) assert.equal(x.text, x.means);
    [...x.text].forEach((c, i) => { if (c !== x.means[i]) { assert.equal({N: '9', T: '0', A: '1', E: '5'}[c], x.means[i]); seen.add(c); } });
    if (kind === 'pota' || kind === 'grid') assert.equal(x.text, x.means); if (kind === 'grid') assert(/^[A-R]{2}\d\d([A-X]{2})?$/.test(x.text), x.text);
    const clips = new Set(C.allClips()); for (const p of C.spoken(x.means)) assert(clips.has(p), `${x.means}: ${p}`);
  }
  assert.deepEqual([...seen].sort(), ['A', 'E', 'N', 'T']);
});
T('a cut number is right as sent and as its digit, but a letter is not', () => {
  const ok = (sent, means, typed) => { const g = [...sent.replace(/ /g, '')], m = [...means.replace(/ /g, '')], t = [...typed]; return C.align(g, t, (i, j) => g[i] === t[j] || m[i] !== g[i] && m[i] === t[j]).res.map(r => +r.ok).join(''); };
  for (const t of ['599042', '5NN042', '5NNT42', '59NT42']) assert.equal(ok('5NN T42', '599 042', t), '111111', t);
  assert.equal(ok('5NN T42', '599 042', '5NN742'), '111011'); assert.equal(ok('CN84', 'CN84', 'C984'), '1011'); assert.equal(ok('5NN T42', '599 042', '59T42').split('0').length, 2);
});
T('your own text', () => {
  assert.deepEqual(C.parseCustom('cq pota de w9xyz\n\n  tnx fer call \r\nDon\u2019t'), ['CQ POTA DE W9XYZ', 'TNX FER CALL', 'DONT']); assert.deepEqual(C.parseCustom('cq pota\nde', false), ['CQ', 'POTA', 'DE']);
  assert.deepEqual(C.parseCustom('ur 599 = name sam <SK>\nUS-1234 +'), ['UR 599 <BT> NAME SAM <SK>', 'US 1234 <AR>']); assert.deepEqual(C.parseCustom(' \n \u00e9\u00e9 <script> \n'), ['SCRIPT']); assert.deepEqual(C.parseCustom(''), []); assert.deepEqual(C.parseCustom(null), []);
  const long = C.parseCustom('WORD '.repeat(400)); assert(long.every(x => x.length <= 40) && long.join(' ').split(' ').length === 400); assert.equal(C.parseCustom('A\n'.repeat(900)).length, 200); assert.equal(C.parseCustom('X'.repeat(90)).length, 1);
  assert.deepEqual(C.spokenText('TNX SAM W9XYZ'), null); const ok = C.spokenText('TNX BOB W9'), clips = new Set(C.allClips()); assert(ok && ok.every(x => clips.has(x)) && ok.slice(-2).join('') === 'W9', String(ok));
});
T('the pause before another group is not part of the rhythm', () => {
  const E = []; let t = 0; for (let g = 0; g < 6; g++) { t += 1500; for (let c = 0; c < 3; c++) { if (c) t += 180; for (let i = 0; i < 2; i++) { E.push({e: '.', t, d: 60, sep: i ? 'el' : c ? 'ch' : 'new'}); t += 60 + (i ? 0 : 60); } } }
  const f = C.fistStats(E); assert(Math.abs(f.chGap - 3) < .05); assert.equal(f.wdGap, null); assert.equal(f.apart, false);
});
T('element spacing is exactly one dit', () => { const r = rig(cfg('iambicA')); r.k.press('.'); r.run(500); r.k.release('.'); r.run(2000); for (let i = 1; i < r.el.length; i++) assert.equal(r.el[i][1] - r.el[i-1][1], 120); });
T('single paddle taps with dot memory: N', () => { const r = rig(cfg('iambicA')); r.k.press('-'); r.run(50); r.k.release('-'); r.run(100); r.k.press('.'); r.run(130); r.k.release('.'); r.run(2000); assert.equal(r.out[0], 'N'); });
T('contact chatter never adds or drops an element, any character, every paddle mode, 10-35 wpm', () => { let k = 0; for (const type of ['iambicA', 'iambicB', 'ultimatic']) for (const wpm of [10, 15, 18, 25, 35]) for (const c of Object.keys(C.MORSE)) for (const at of ['press', 'release', 'both']) { const r = rig(cfg(type, wpm)), d = 1200 / wpm; let t = 0;
  for (const e of C.MORSE[c]) { const len = e === '.' ? d : 3 * d, hold = Math.max(24, len * .7); const ev = [[t, 'press']]; if (at !== 'release') ev.push([t + 3, 'release'], [t + 6, 'press']); ev.push([t + hold, 'release']); if (at !== 'press') ev.push([t + hold + 3, 'press'], [t + hold + 7, 'release']);
    for (const [x, a] of ev) { r.run(x); r.k[a](e); } t += len + d + 1; } r.run(t + 3000); assert.equal(r.out[0], c, `${type} ${wpm} ${c} ${at}`); k++; } console.log('  ', k, 'cases'); });
T('a real second tap still counts: I from two quick dit taps', () => { const r = rig(cfg('iambicA')); r.k.press('.'); r.run(20); r.k.release('.'); r.run(50); r.k.press('.'); r.run(75); r.k.release('.'); r.run(2000); assert.equal(r.out[0], 'I'); });
T('straight key decodes every character, with 20% timing wobble', () => { for (const c of Object.keys(C.MORSE)) { const r = rig(cfg('straight')); let t = 0; const w = () => .8 + .4 * rng(); for (const e of C.MORSE[c]) { r.k.press('.'); t += (e === '.' ? 60 : 180) * w(); r.run(t); r.k.release('.'); t += 60 * w(); r.run(t); } r.run(t + 2000); assert.equal(r.out[0], c); } });

// QSOs: play the suggested line each turn; every type and role must complete
const me = {call: 'W9XYZ', name: 'SAM', state: 'OR', qth: 'SALEM', class: '1D', section: 'OR', number: ''};
T('all QSO types and roles finish using the suggestions, 200 random partners each', () => { for (const t in C.TYPES) for (const run of [false, true]) for (let i = 0; i < 200; i++) { const q = new C.Qso(t, run, me, rng), log = []; const s = q.start(); if (s) log.push('< ' + s); let k = 0; while (!q.done && k++ < 8) { const u = q.suggest(); const r = q.receive(u); log.push('> ' + u); if (r.say) log.push('< ' + r.say); if (r.note) log.push('! ' + r.note); if (r.say) C.tokenize(r.say); }
  if (!q.done || log.some(l => /^< .*\?$/.test(l) && !/HW/.test(l))) { console.log(t, run, log.join('\n')); assert.fail('stuck'); }
  if (i === 0) console.log(`  -- ${t} ${run ? 'you run' : 'you answer'}\n   ` + log.join('\n   ')); const truth = Object.fromEntries(q.fields.map(f => [f, q.p[f]])); assert(q.check(truth).every(x => x.ok)); } });
T('partial and wrong calls', () => { let q = new C.Qso('pota', false, me, rng); console.log('   W9XY ->', q.receive('W9XY').say, '| W9XYA ->', q.receive('W9XYA').say, '| ZZ ->', q.receive('ZZZ').say, '| spaced ->', q.receive('W 9 X Y Z').say, '| no rst ->', q.receive('<BK> TU').say, '| STATE? ->', q.receive('STATE?').say, '| AGN ->', q.receive('AGN').say);
  q = new C.Qso('pota', true, me, rng); assert.equal(q.receive('HELLO').say, null); q.receive('CQ POTA DE W9XYZ'); const c = q.p.call; console.log('   ', c, 'partial ->', q.receive(c.slice(0, 2) + '?').say, '| call only ->', q.receive(c).say); });
T('BKG: asks for the proper roger once, QRL gets silence', () => { let q = new C.Qso('bkg', false, me, rng); q.receive('W9XYZ'); assert.equal(q.receive('R UR 599 599 OR BK').say, 'PROPER R?'); assert(/EN EN TU 73/.test(q.receive('EN EN UR 599 OR').say)); assert(/BKG \d+ \d+/.test((q = new C.Qso('bkg', false, me, rng), q.receive('W9XYZ'), q.receive('NR?').say)));
  q = new C.Qso('bkg', true, me, rng); assert.equal(q.receive('QRL?').say, null); assert.equal(q.receive('CQ BKG DE W9XYZ K').say, q.p.call); });
T('AI reply clean-up', () => { assert.equal(C.cleanAi('<think>hmm</think> w9xyz de w7abc = ur 599 + "ok" <BK> <foo>'), 'W9XYZ DE W7ABC <BT> UR 599 <AR> OK <BK> FOO'); });
T('response times: median, right answers only, merge', () => {
  const S1 = {}, S2 = {}; let t = 1; for (const [ok, ms] of [[true, 500], [true, 9000], [false, 100], [true, null]]) C.record(S1, 'K', ok, 'M', 'a', t++, ms);
  assert.equal(S1.K.m.length, 2); assert.equal(C.pace(S1.K), null); assert.equal(C.pace(undefined), null); C.record(S1, 'K', true, 'K', 'a', t++, 700); assert.equal(C.pace(S1.K), 700);
  for (let i = 0; i < 30; i++) C.record(S2, 'K', true, 'K', 'b', 100 + i, 300 + i); assert.equal(S2.K.m.length, 20); C.record(S2, 'M', true, 'M', 'b', 200); assert(!('m' in S2.M));
  const D = s => ({epoch: 0, stats: {rx: s, tx: {}}, best: {rx: {}, tx: {}}, latest: {}}), a = D(S1), b = D(S2), M = C.mergeDoc, eq = (x, y) => assert.equal(C.canon(x), C.canon(y));
  eq(M(a, b), M(b, a)); eq(M(M(a, b), b), M(a, b)); eq(M(a, a), a); assert.equal(M(a, b).stats.rx.K.m.length, 20);
  const old = JSON.parse(JSON.stringify(b)); delete old.stats.rx.K.m; eq(M(old, a).stats.rx.K.m, a.stats.rx.K.m); });
T('slow characters join the weak list and leave it', () => {
  const s = {}; let t = 1; const add = (c, n, ms, ok = true) => { for (let i = 0; i < n; i++) C.record(s, c, ok, 'E', 'a', t++, ms); };
  add('K', 5, 600); add('M', 5, 3000); assert.deepEqual(C.slow(s, C.ALL), []); add('R', 5, 700); add('S', 5, 800);
  assert.deepEqual(C.slow(s, C.ALL), ['M']); assert.deepEqual(C.weak(s, C.ALL), ['M']); assert.deepEqual(C.weak(s, ['K', 'R']), []); assert.deepEqual(C.missed(s, C.ALL), []);
  add('U', 6, 500); add('U', 4, null, false); add('A', 5, 2000); assert.deepEqual(C.weak(s, C.ALL), ['U', 'M', 'A']);
  let n = 0; while (C.slow(s, ['M']).length) { add('M', 1, 700); n++; } console.log('   fast answers needed to clear', n); assert(n <= 6);
  const f = {}; for (const [c, ms] of [['K', 300], ['M', 300], ['R', 900]]) for (let i = 0; i < 3; i++) C.record(f, c, true, c, 'a', t++, ms); assert.deepEqual(C.slow(f, C.ALL), []); });
T('keyer: a late lift adds an element, and quick taps are remembered', () => {
  // ms clock; each step: [time, 'p'|'r', element]. 18 wpm, dit 66.7 ms
  const run = (type, steps) => {
    let now = 0, q = [], out = ''; const io = {now: () => now, timer: (f, ms) => { const t = {at: now + Math.max(0, ms), f}; q.push(t); return t; }, clear: t => { q = q.filter(x => x !== t); },
      element: () => {}, tone: () => {}, char: (c, p) => { out += p + ' '; }, word: () => {}};
    const k = new C.Keyer(io, {type, wpm: 18, charGapDits: 3, wordGapDits: 7}); const ev = steps.map(([t, a, e]) => ({at: t, f: () => a === 'p' ? k.press(e) : k.release(e)}));
    q.push(...ev); for (let i = 0; i < 2000 && q.length; i++) { q.sort((a, b) => a.at - b.at); const t = q.shift(); now = t.at; t.f(); } return out.trim();
  };
  // G: hold dah for two dahs, press dit during the second, lift dah late (after the dit ends), then dit
  const G = [[0, 'p', '-'], [400, 'p', '.'], [430, 'r', '.'], [720, 'r', '-']];
  assert.equal(run('iambicA', G), '--.-');
  // P: dit, then dah held for two (dit lifted late), dit pressed with dah still held, dah lifted late
  const P = [[0, 'p', '.'], [60, 'p', '-'], [150, 'r', '.'], [560, 'p', '.'], [590, 'r', '.'], [800, 'r', '-']];
  assert.equal(run('iambicB', P), '.--.-');
  // clean single taps still work, and holding one paddle repeats it
  assert.equal(run('iambicA', [[0, 'p', '-'], [50, 'r', '-'], [400, 'p', '.'], [430, 'r', '.']]), '-.');
  assert.equal(run('iambicA', [[0, 'p', '.'], [450, 'r', '.']]), '....');
  // a quick tap of the other paddle during an element is remembered
  assert.equal(run('iambicA', [[0, 'p', '-'], [40, 'p', '.'], [70, 'r', '.'], [100, 'r', '-']]), '-.'); });
T('merge: order does not matter, repeat changes nothing, nothing lost', () => {
  const mk = (dev, t0, n) => { const d = {epoch: 0, stats: {rx: {}, tx: {}}, best: {rx: {koch: {0: {new: rng()}}}, tx: {}}, latest: {'set.cw': [10 + n, t0]}}; for (let i = 0; i < n; i++) C.record(d.stats.rx, C.ALL[Math.floor(rng() * 5)], rng() > .4, 'M', dev, t0 + i * 3); return d; };
  const a = mk('a', 1000, 40), b = mk('b', 1001, 30), c = mk('c', 1002, 25), M = C.mergeDoc, eq = (x, y) => assert.equal(C.canon(x), C.canon(y));
  eq(M(a, b), M(b, a)); eq(M(M(a, b), c), M(a, M(b, c))); eq(M(M(a, b), b), M(a, b)); const m = M(M(a, b), c);
  assert.equal(Object.values(m.stats.rx).reduce((s, x) => s + C.tries(x), 0), 95); assert(Object.values(m.stats.rx).every(x => x.r.length <= 20));
  const z = {epoch: 5000, stats: {rx: {}, tx: {}}, best: {rx: {}, tx: {}}, latest: {}}; assert.equal(Object.keys(M(z, a).stats.rx).length, 0); assert.equal(M(a, z).latest['set.cw'][0], 50); });
T('goodbye and roger are whole words', () => { const me = {call: 'W9XYZ', state: 'OR', name: 'SAM', qth: 'SALEM'};
  const ends = t => { const q = new C.Qso('pota', true, me); q.receive('CQ CQ DE W9XYZ W9XYZ K'); q.receive(`${q.p.call} UR 5NN OR K`); return !!q.receive(t.replace('CALL', q.p.call)).done; };
  for (const t of ['TU 73', 'R TU', 'R R TU 73 E E', '73', 'E E', 'EE', '<BK> R R TU CALL 73 DE W9XYZ E E', 'RTU73', 'TNX', 'TNX FER QSO', 'R', 'QSL TU', 'CALL TU', '<SK>', 'TU73DEW9XYZEE']) assert(ends(t), t + ' should end the contact');
  for (const t of ['QTH TULSA', 'NAME KEENE', 'I ASK', 'BEEN COLD', 'QTH KEENE NH', 'WHAT']) assert(!ends(t), t + ' should not end the contact'); });
T('procedure words inside a call sign are not requests', () => { const me = {call: 'W9XYZ', state: 'OR', name: 'SAM', qth: 'SALEM', class: '1D', section: 'OR'};
  for (const call of ['W7AGN', 'KA9RPT', 'W1QRS', 'K5CQ', 'N4TU', 'W5NN', 'K7SK', 'WB2QTH', 'W1QRZ', 'KC1RST', 'W7TNX']) for (const t in C.TYPES) for (const run of [false, true]) { const q = new C.Qso(t, run, me); q.p.call = call; if (q.cq) q.cq = q.cq.replace(/DE \S+ \S+/, `DE ${call} ${call}`); let last = '', k = 0; while (!q.done && k++ < 12) { const r = q.receive(q.suggest(last)); assert(!r.slower, call + ' was read as QRS'); if (r.say) last = r.say; } assert(q.done, `${call} ${t} ${run} got stuck`); } });
T('weak list of one does not fill the lesson', () => { const st = {}; for (const c of C.learned('koch', 4)) for (let i = 0; i < 10; i++) C.record(st, c, true, c, 'd', i, c === 'T' ? 1600 : 850);
  assert.deepEqual(C.weak(st, C.learned('koch', 4)), ['T']); const b = C.lessonBags('weak', 'koch', 4, st).filter(x => x.chars.length), sum = b.reduce((n, x) => n + x.p, 0); assert(b[0].p / sum < .4, 'share ' + b[0].p / sum); });
T('confusions and dedicated contrast groups', () => {
  const st = {};
  for (let i = 0; i < 4; i++) C.record(st, 'H', false, '5', 'a', i + 1);
  for (let i = 0; i < 2; i++) C.record(st, '5', false, 'H', 'b', i + 10);
  for (let i = 0; i < 3; i++) C.record(st, 'B', false, '6', 'a', i + 20);
  C.record(st, 'K', false, 'M', 'a', 30);      // below min=2
  const pairs = C.confusions(st, C.ALL, 2, 6);
  assert.equal(pairs.length, 2);
  assert.deepEqual({a: pairs[0].a, b: pairs[0].b, n: pairs[0].n, ab: pairs[0].ab, ba: pairs[0].ba}, {a: 'H', b: '5', n: 6, ab: 4, ba: 2});
  assert.equal(pairs[1].a, 'B'); assert.equal(pairs[1].b, '6'); assert.equal(pairs[1].n, 3);
  const groups = C.makeConfGroups(pairs, [2, 3, 4, 2, 3, 4], rng);
  assert.equal(groups.length, 6);
  for (const g of groups) {
    const u = [...new Set(g)].sort().join('');
    assert(u === '5H' || u === '6B', 'each contrast group tests one pair with both chars: ' + g.join(''));
  }
  const singles = C.makeConfGroups(pairs, [1, 1, 1, 1], rng);
  assert(singles.every(g => g.length === 1 && ['H', '5', 'B', '6'].includes(g[0])));
  // Once both characters of a pair have 20 clean tries in a row, the pair leaves the list
  for (let i = 0; i < 20; i++) { C.record(st, 'H', true, 'H', 'a', 40 + i); C.record(st, '5', true, '5', 'b', 40 + i); }
  const after = C.confusions(st, C.ALL, 2, 6);
  assert.equal(after.length, 1); assert.equal(after[0].a, 'B'); assert.equal(after[0].b, '6');
});
T('fistStats computes WPM, dah:dit ratio and letter/word gaps', () => {
  assert.equal(C.fistStats([]), null);
  // 20 wpm (dit = 60 ms, dah = 180 ms, elGap = 60 ms, chGap = 180 ms, wdGap = 420 ms)
  const elms = []; let t = 0;
  const push = (pat, sep) => { [...pat].forEach((e, i) => { const d = e === '.' ? 60 : 180; elms.push({e, t, d, sep: i ? 'el' : sep}); t += d + (i < pat.length - 1 ? 60 : 0); }); };
  push('.-', 'wd'); t += 180; push('-...', 'ch'); t += 180; push('-.-.', 'ch'); t += 420; push('-.', 'wd'); t += 180; push('--', 'ch');
  const f = C.fistStats(elms);
  assert.equal(f.wpm, 20);
  assert(Math.abs(f.ratio - 3) < 0.05, 'ratio ' + f.ratio);
  assert(Math.abs(f.elGap - 1) < 0.05, 'elGap ' + f.elGap);
  assert(Math.abs(f.chGap - 3) < 0.05, 'chGap ' + f.chGap);
  assert(Math.abs(f.wdGap - 7) < 0.05, 'wdGap ' + f.wdGap);
});
T('letter and word gaps are told apart by comparing them, not by a fixed limit', () => {
  const dit = 66.7, key = (words, lg, wg, seed, wob = 0) => {      // lg, wg: gaps in dits. The app calls anything over 5 dits a new word.
    const elms = [], r = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }, n = () => Math.exp(wob * (r() + r() + r() + r() - 2) * 1.73); let t = 0;
    words.forEach((w, k) => [...w].forEach((c, j) => { const g = !k && !j ? 0 : (j ? lg : wg) * n(); t += g * dit; [...C.MORSE[c]].forEach((e, i) => { const d = e === '.' ? dit : 3 * dit; elms.push({e, t, d, sep: i ? 'el' : g > 5 ? 'wd' : 'ch'}); t += d + (i < C.MORSE[c].length - 1 ? dit : 0); }); }));
    return C.fistStats(elms.slice(-60));
  };
  const near = (x, y, by) => assert(x !== null && Math.abs(x / y - 1) < by, `${x} instead of ${y}`), W = ['CQ', 'CQ', 'DE', 'W9XYZ', 'W9XYZ'];
  let f = key(W, 3, 7, 5); near(f.chGap, 3, .02); near(f.wdGap, 7, .02); assert.equal(f.apart, false);
  f = key(W, 7, 14, 5); near(f.chGap, 7, .02); near(f.wdGap, 14, .02); assert.equal(f.apart, true);      // all of these were called word gaps before
  f = key(['W9XYZ', 'W9XYZ'], 6, 6, 5); near(f.chGap, 6, .02); assert.equal(f.wdGap, null);
  f = key(['W9XYZ', 'W9XYZ', 'W9XYZ'], 4, 40, 5); near(f.chGap, 4, .02); assert.equal(f.wdGap, null);      // a rest is not a word gap
  let bad = 0; for (let s = 1; s <= 300; s++) { const q = key(W, 4.5, 11, s * 7919, .2); if (!(q.wdGap && Math.abs(q.chGap / 4.5 - 1) < .25 && Math.abs(q.wdGap / 11 - 1) < .35)) bad++; }
  assert(bad < 15, bad + ' of 300 uneven tries were read wrong');
  bad = 0; for (let s = 1; s <= 300; s++) { const q = key(['W9XYZQRST'], 4.5, 11, s * 7919, .2); if (q.wdGap) bad++; } assert(bad < 30, bad + ' of 300 found words where there were none');
});
T('schedule with human/straight-key fist stays valid and varies timing', () => {
  const words = C.tokenize('CQ DE W1AW K'), tm = C.timing(25, 25), exact = C.schedule(words, tm);
  for (const fist of [1, 2]) {
    const s = C.schedule(words, tm, {fist, rng});
    assert.equal(s.events.length, exact.events.length);
    assert.equal(s.starts.length, exact.starts.length);
    for (let i = 0; i < s.events.length; i++) {
      assert(s.events[i].d >= 0.015, 'min element duration');
      if (i) assert(s.events[i].t >= s.events[i - 1].t + s.events[i - 1].d + 0.014, 'non-overlapping');
    }
    assert(s.events.some((e, i) => Math.abs(e.d - exact.events[i].d) > 0.0005), 'timing differs from machine');
  }
});
T('mergeDoc preserves unknown top-level keys commutatively and ignores unsafe keys', () => {
  const base = {epoch: 0, stats: {rx: {}, tx: {}}, best: {rx: {}, tx: {}}, latest: {}};
  const a = {...base, days: {'2026-12-30': {dev1: [120, 40, 1]}}};
  const b = {...base, extraFlag: 42};
  const M = C.mergeDoc, eq = (x, y) => assert.equal(C.canon(x), C.canon(y));
  eq(M(a, b), M(b, a)); eq(M(M(a, b), b), M(a, b));
  const m = M(a, b);
  assert.deepEqual(m.days, a.days); assert.equal(m.extraFlag, 42);
  const bad = JSON.parse('{"epoch":0,"stats":{"rx":{},"tx":{}},"best":{"rx":{},"tx":{}},"latest":{},"__proto__":{"polluted":1},"constructor":123}');
  const mb = M(base, bad);
  assert(!Object.prototype.hasOwnProperty.call(mb, 'constructor'));
  assert.equal(({}).polluted, undefined);
});

// ---- 1.4 step 3: CWT, park to park, and what was sent in a contact
const until = (type, run, mine, phase) => { const q = new C.Qso(type, run, {...me, ...mine}, rng); for (let i = 0; i < 6 && q.phase !== phase; i++) q.receive(q.suggest()); return q; };
T('CWT and park to park: made-up details', () => {
  let num = 0; for (let i = 0; i < 2000; i++) { const a = new C.Qso('cwt', false, me, rng).p, b = new C.Qso('p2p', false, me, rng).p; if (/^\d+$/.test(a.cwt)) { num++; assert(/^\d{3,4}$/.test(a.cwt) && !/^[1-5][1-9][1-9]$/.test(a.cwt), a.cwt); } else assert.equal(a.cwt, a.state); assert(/^US \d{4}$/.test(b.park), b.park); }
  assert(num > 1400 && num < 1600, String(num));
});
T('CWT: your number or your state, and what they ask for', () => {
  let q = until('cwt', false, {cwtNum: '1092'}, 'ex'); assert.equal(q.suggest(), 'SAM 1092'); assert.equal(q.receive('SAM').say, 'NR?'); assert.equal(q.suggest('NR?'), '1092'); assert(/^TU/.test(q.receive('1092').say));
  q = until('cwt', false, {cwtNum: '1092'}, 'ex'); assert(/^TU/.test(q.receive('SAM 1TN2').say), 'cut numbers');
  q = until('cwt', false, {}, 'ex'); assert.equal(q.receive('SAM').say, 'STATE?'); assert.equal(q.suggest('STATE?'), 'OR OR'); assert(/^TU/.test(q.receive('OR').say));
  q = until('cwt', false, {}, 'ex'); assert.equal(q.receive('OR').say, 'NAME?');
  for (const ask of ['NR?', 'STATE?', 'QTH?', 'CWT?']) { q = until('cwt', false, {}, 'ex'); assert.equal(q.receive(ask).say, `${q.p.cwt} ${q.p.cwt}`, ask); } q = until('cwt', false, {}, 'ex'); assert.equal(q.receive('NAME?').say, `${q.p.name} ${q.p.name}`); assert.equal(q.receive('AGN').say, `${q.p.name} ${q.p.name}`);
});
T('park to park: report and park, sent in any usual way', () => {
  for (const [sent, say] of [['UR 5NN US 0001 OR', null], ['UR 599 599 US 4599', null], ['BK UR 5NN 5NN CA 0182 CA 0182 ON', null], ['R 5NN US TTT1 OR', null], ['UR599599US1234OR', null], ['GM UR 5NN K 1234 OR', null],
    ['US 1599 OR', 'RST?'], ['UR 5NN 5NN OR', 'PARK?'], ['UR 599 599 OR', 'PARK?'], ['R TU', 'RST?']]) { const q = until('p2p', false, {}, 'ex'), r = q.receive(sent).say; say ? assert.equal(r, say, sent) : assert(/TU 73/.test(r), sent + ' -> ' + r); }
  let q = until('p2p', false, {park: 'ca-0182'}, 'ex'); assert.equal(q.suggest(), '<BK> R UR 5NN CA 0182 OR <BK>'); assert.equal(q.receive('UR 5NN').say, 'PARK?'); assert.equal(q.suggest('PARK?'), 'CA 0182 CA 0182'); assert(/TU 73/.test(q.receive('CA 0182').say));
  for (const ask of ['PARK?', 'REF?', 'PARK AGN']) { q = until('p2p', false, {}, 'ex'); assert.equal(q.receive(ask).say, `${q.p.park} ${q.p.park}`, ask); }
  q = new C.Qso('p2p', false, me, rng); assert.equal(q.receive('P2P').say, '?'); assert.equal(q.receive('P2P W9XY').say, 'W9XY?'); assert(q.receive('P2P W9XYZ W9XYZ').say.includes(q.p.park));
  q = new C.Qso('p2p', false, {...me, call: 'W2PP'}, rng); assert(q.receive('P2P W2PP').say.includes(q.p.park)); q = new C.Qso('p2p', true, me, rng); q.receive('CQ POTA DE W9XYZ'); assert.equal(q.idle(), 'P2P ' + q.p.call);
  assert.equal(new C.Qso('p2p', true, {...me, park: 'US-1234, US-5678'}, rng).me.park, 'US 1234');
});
T('NR? without a number in the contact is only a repeat', () => { for (const t of ['pota', 'sota', 'sst']) { const q = until(t, false, {}, 'ex'), last = q.last; assert.equal(q.receive('NR?').say, last, t); } const q = until('skcc', false, {}, 'ex'); assert.equal(q.receive('NR?').say, `NR ${q.p.number} ${q.p.number}`); });
T('parks and numbers in the log, the file and plain English', () => {
  for (const x of ['US-1482', 'US 1482', 'us1482']) assert(C.logOk('park', x, {park: 'US 1482'}), x); assert(!C.logOk('park', 'US 1483', {park: 'US 1482'}));
  const f = C.adif([{t: 1e12, c: 'K7ABC', k: 'p2p', f: {rst: '5NN', park: 'us 1482', state: 'OR'}, n: 4, of: 4, me: 'W9XYZ'}, {t: 1e12, c: 'K7ABC', k: 'cwt', f: {name: 'BOB', cwt: '1842'}, n: 3, of: 3, me: 'W9XYZ'}, {t: 1e12, c: 'K7ABC', k: 'cwt', f: {name: 'SUE', cwt: 'WA'}, n: 3, of: 3, me: 'W9XYZ'}], 'x').split('<EOR>');
  assert(f[0].includes('<SIG:4>POTA <SIG_INFO:7>US-1482 ') && f[1].includes(', CWops 1842. Copied') && !f[1].includes('<STATE') && f[2].includes('<STATE:2>WA ') && !f[2].includes('CWops 1'), f.join('\n')); for (const m of f.join('').matchAll(/<(\w+):(\d+)>([^<]*?) (?=<|$)/g)) assert.equal(m[3].length, +m[2], m[0]);
  assert.equal(C.plain('W9XYZ GM UR 5NN 5NN US 1482 US 1482 OR <BK>'), 'W9XYZ. Good morning. Your signal report is 599. Park US-1482. I am in OR. Back to you.'); assert(/I am in GA \(Georgia\)/.test(C.plain('UR 5NN US 1482 GA')), C.plain('UR 5NN US 1482 GA'));
  assert.equal(C.plain('P2P K7ABC'), 'Park to park, K7ABC'); assert.equal(C.plain('PARK?'), 'What is your park?'); assert(!/Park/.test(C.plain('RIG HR IC 7300 ES FT 8910 NR 12345'))); assert(C.codesIn('CQ CWT DE K7ABC').some(c => c[0] === 'CWT') && C.codesIn('P2P K7ABC').some(c => c[0] === 'P2P') && C.codesIn('PARK?').some(c => c[0] === 'PARK?'));
});
T('an AI partner may not change a park or a number', () => {
  let q = new C.Qso('p2p', false, {...me, park: 'US-0777'}, rng); q.p.park = 'US 1482'; q.p.rst = '5NN'; const ok = t => C.aiOk(q, t);
  assert(ok('W9XYZ GM UR 599 599 US 1482 US 1482 OR <BK>') && ok('R R US 0777 TU 73') && ok('US 1482 US 1482')); assert(!ok('UR 599 599 US 1842') && !ok('UR 559 559 US 1482'));
  q = new C.Qso('cwt', false, {...me, cwtNum: '559'}, rng); q.p.cwt = '1842'; assert(ok('W9XYZ BOB 1842') && ok('R 559 559 TU 73') && !ok('W9XYZ BOB 1482')); for (const t of ['cwt', 'p2p']) { q = new C.Qso(t, false, me, rng); const p = C.aiPrompt(q); assert(!/undefined/.test(p) && p.includes(t === 'cwt' ? `CWops number or state ${q.p.cwt}` : `park reference ${q.p.park}`), p); }
});
T('the log keeps what was sent for the newest 50, whatever the order of syncing', () => {
  const e = (i, x = {}) => ({id: 'a' + i, t: i, c: 'K7ABC', tr: {call: 'K7ABC'}, air: [[0, 'CQ']], ...x}), A = Array.from({length: 60}, (_, i) => e(i)), B = Array.from({length: 40}, (_, i) => e(i + 40.5)), one = C.mergeLog(A, B), two = C.mergeLog(C.mergeLog(B), C.mergeLog(A));
  assert.deepEqual(one, two); assert.deepEqual(C.mergeLog(one, one), one); assert.equal(one.length, 100); assert.equal(one.filter(x => x.air).length, 50); assert(one.slice(-50).every(x => x.air && x.tr)); assert(!('air' in one[0]) && one[0].c === 'K7ABC');
  const bare = {id: 'a59', t: 59, c: 'K7ABC'}; assert.deepEqual(C.mergeLog([bare], A), C.mergeLog(A, [bare]));
  const t = C.talk(Array.from({length: 40}, (_, i) => ({who: i % 2 ? 'me' : 'them', t: 'T' + i}))); assert.equal(t.length, 24); assert.deepEqual(t[23], [1, 'T39']); const long = C.talk(Array.from({length: 20}, () => ({who: 'them', t: 'X'.repeat(200)}))); assert.equal(long.length, 7);
  assert(C.goodTalk(e(1)) && C.goodTalk({}) && !C.goodTalk({air: 'x'}) && !C.goodTalk({air: [[1, 5]]}) && !C.goodTalk({tr: {call: 5}}) && !C.goodTalk({tr: []}));
});

// ---- 1.4 step 4: practice time
T('practice time: merging in any order, nothing counted twice, 90 days kept', () => {
  const day = i => new Date(Date.UTC(2026, 0, 1 + i)).toISOString().slice(0, 10), make = (dev, from, n) => Object.fromEntries(Array.from({length: n}, (_, i) => [day(from + i), {[dev]: [Math.floor(rng() * 999), i]}]));
  const a = make('aa', 0, 70), b = make('bb', 40, 70), c = {...make('aa', 60, 40)}, m = C.mergePractice, all = m(m(a, b), c);
  assert.deepEqual(m(a, m(b, c)), all); assert.deepEqual(m(m(c, b), a), all); assert.deepEqual(m(all, all), all); assert.deepEqual(m(all), all); assert.equal(Object.keys(all).length, 90); assert.equal(Object.keys(all).at(-1), day(109)); assert.equal(Object.keys(all)[0], day(20));
  assert.deepEqual(m({'2026-01-01': {aa: [10, 5], bb: [1, 1]}}, {'2026-01-01': {aa: [12, 4]}}), {'2026-01-01': {aa: [12, 5], bb: [1, 1]}}); assert.deepEqual(m({'2026-01-01': {}}, {'2026-01-01': {constructor: [3, 1]}})['2026-01-01'].constructor, [3, 1]);
  const doc = (epoch, practice) => ({epoch, stats: {rx: {}, tx: {}}, best: {rx: {}, tx: {}}, latest: {}, ...(practice ? {practice} : {})}), P = {'2026-01-01': {aa: [60, 2]}};
  assert.deepEqual(C.mergeDoc(doc(1, P), doc(1)).practice, P); assert.deepEqual(C.mergeDoc(doc(1), doc(1, P)).practice, P); assert(!('practice' in C.mergeDoc(doc(1), doc(1)))); for (const [x, y] of [[doc(1, P), doc(2, {})], [doc(2, {}), doc(1, P)], [doc(2), doc(1, P)]]) assert.deepEqual(C.mergeDoc(x, y).practice, {}, 'erased');
});
T('practice time: today, the week and the streak', () => {
  const sum = (p, t = '2027-03-02') => C.practiceSum(p, t), d = (...x) => ({a: [x[0], 1], b: [x[1] || 0, 2]});
  assert.deepEqual(sum({}).today, [0, 0]); assert.equal(sum({}).streak, 0); assert.equal(sum(undefined).list.length, 30); assert.equal(sum({}).list[29][0], '2027-03-02'); assert.equal(sum({}).list[0][0], '2027-02-01');
  let p = {'2027-03-02': d(40, 30), '2027-03-01': d(600), '2027-02-28': d(60), '2027-02-27': d(59), '2027-02-26': d(900)}, r = sum(p); assert.deepEqual(r.today, [70, 3]); assert.equal(r.streak, 3, 'across the end of a month'); assert.deepEqual(r.week, [70 + 600 + 60 + 59 + 900, 4]);
  p['2027-03-02'] = d(20); assert.equal(sum(p).streak, 2, 'today is not over yet'); delete p['2027-03-01']; assert.equal(sum(p).streak, 0); assert.equal(C.practiceSum({'2026-12-31': d(99), '2027-01-01': d(99)}, '2027-01-01').streak, 2, 'across new year');
});

// ---- 1.4.1: from a review of 1.4.0
T('park to park: a report inside a park number is not a report', () => {
  const say = (sent, mine = {}) => until('p2p', false, mine, 'ex').receive(sent).say, fine = [];
  for (const t of ['US 15NN OR', 'VE 1599 ON', 'US 1599 OR', 'K 4599', 'US T599 OR', 'US 5NNT OR', 'CA 12599 ON']) assert.equal(say(t), 'RST?', t);
  for (const t of ['UR 5NN TN', 'UR 5NN NC', 'UR5NNNC', 'UR 599 599 NY', 'GM 5NN 5NN']) assert.equal(say(t), 'PARK?', t);
  for (const t of ['UR 5NN VE 1599 ON', 'UR 599 599 VE 1599', 'UR5NNNCUS1234', 'UR 5NN TN US 15NN', '5 NN US 1234 OR', 'GM UR 599 K 5991 OH', 'BK 559 CA 0182', 'UR599599VE1599ON']) assert(/TU 73/.test(say(t)), t + ' -> ' + say(t));
  const q = until('p2p', false, {}, 'ex'); assert.equal(q.receive('US 15NN').say, 'RST?'); assert(/TU 73/.test(q.receive('5NN').say), 'one item at a time');
  const r = until('p2p', true, {}, 'call'), c = r.p.call; assert.equal(r.receive(c + ' UR 5NN').say, 'PARK?'); assert(r.receive('US 0001').say.includes(r.p.park));
});
T('CWT: some of the digits cut, also in a short number', () => {
  const say = (sent, cwtNum, name = 'SAM') => until('cwt', false, {cwtNum, name}, 'ex').receive(sent).say;
  for (const t of ['909', 'N09', '9T9', '90N', 'NTN']) assert(/^TU/.test(say('SAM ' + t, '909')), t); assert.equal(say('SAM 908', '909'), 'NR?'); assert.equal(say('ANN', '99', 'ANN'), 'NR?', 'the letters of the name are not the number'); assert(/^TU/.test(say('ANN 9N', '99', 'ANN')));
});
T('your own text: AR, SK and KN without brackets are letters', () => {
  assert.deepEqual(C.parseCustom('AR SK = <KN> KN', false), ['AR', 'SK', '<BT>', 'KN', 'KN']); for (const x of C.parseCustom('a <KN> <AR> + = & * (x) KN!', false)) for (const c of C.tokenize(x).flat()) assert(C.ALL.includes(c), c);
  assert.deepEqual(C.spokenText('AR'), ['A', 'R']); assert.deepEqual(C.spokenText('<AR>'), ['end of message']); assert.equal(C.spokenText('CQ POTA'), null);
});

// ---- 1.4.2: from a review of 1.4.1
T('park to park: word boundaries, and portable call signs', () => {
  const say = (sent, mine = {}) => until('p2p', false, mine, 'ex').receive(sent).say;
  for (const t of ['R 5NN 5NNTX', 'GA 5NN 5NNNC', '<BK> R 5NN 5NNN <BK>', 'R 5NN 5999', 'UR 5NN 1234', 'UR 5NN TN <BK>']) assert.equal(say(t), 'PARK?', t);
  for (const t of ['UR 5NN US 59959 NY', 'UR 5NN US 12 34 OR', 'UR 5NN US 1 2 3 4', 'UR5NNUS1599OR', '5NNK5990OR', 'UR 5 NN US 1234 OR']) assert(/TU 73/.test(say(t)), t + ' -> ' + say(t));
  assert.equal(say('DE R5NN/P US 1234', {call: 'R5NN/P'}), 'RST?'); assert.equal(say('DE W1234/P UR 5NN', {call: 'W1234/P'}), 'PARK?'); assert(/TU 73/.test(say('DE W1234/P UR 5NN US 1234', {call: 'W1234/P'})));
});
T('park to park: 4000 complete reports are all accepted, and without the park or the report they never are', () => {
  const R = a => a[Math.floor(rng() * a.length)], ST = ['TN', 'TX', 'NC', 'ND', 'NE', 'NH', 'NJ', 'NM', 'NV', 'NY', 'MN', 'IN', 'CT', 'MT', 'UT', 'OR', 'WA', 'K', 'AR'], PRE = ['US', 'VE', 'CA', 'GB', 'K', 'JA', 'DL'];
  for (let i = 0; i < 4000; i++) {
    const rst = R(['5NN', '599', '559', '339', '579', '449', '55N']), rep = R(['', 'UR ', 'R UR ', 'BK UR ', 'GM UR ', 'GA ', 'R ']) + R([rst, rst + ' ' + rst]), d = String(1 + Math.floor(rng() * 12999)).padStart(4, '0'), num = R([d, d, d.replace(/0/g, 'T'), d.replace(/9/g, 'N')]), park = R(PRE) + R([' ', ' ', '']) + (/\d/.test(num) ? num : d), st = R(ST), end = R(['', ' <BK>', ' K']);
    const say = t => until('p2p', false, {}, 'ex').receive(t).say, all = `${rep} ${park} ${st}${end}`; assert(/TU 73/.test(say(all)), all + ' -> ' + say(all)); assert.equal(say(`${rep} ${st}${end}`), 'PARK?', `${rep} ${st}${end}`); assert.equal(say(`${park} ${st}${end}`), 'RST?', `${park} ${st}${end}`);
  }
});
T('CWT: letters of a name or a state are not a number', () => {
  const say = (sent, name, cwtNum) => until('cwt', false, {name, cwtNum}, 'ex').receive(sent).say;
  assert.equal(say('DANN', 'DANNY', '99'), 'NR?'); assert.equal(say('DAN TENN', 'DAN', '99'), 'NR?'); for (const [t, n, c] of [['DANN 9N', 'DANNY', '99'], ['DANN N9', 'DANNY', '99'], ['DANN 99', 'DANNY', '99'], ['SAMN09', 'SAM', '909'], ['SAM N 0 9', 'SAM', '909'], ['SAM NR N09', 'SAM', '909'], ['SAM 1TN2', 'SAM', '1092']]) assert(/^TU/.test(say(t, n, c)), t);
});
T('own text in words: AR and SK without brackets stay letters', () => {
  assert.equal(C.plain('AR SK', true), 'AR SK'); assert(/I am in AR \(Arkansas\)/.test(C.plain('UR 599 AR', true))); assert.equal(C.plain('73 <SK>', true), 'Best regards. End of contact.'); assert.equal(C.plain('73 SK'), 'Best regards. End of contact.');
});

console.log(n, 'tests passed');
