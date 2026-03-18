import { fileURLToPath } from 'url';
import path from 'path';
import fs from 'fs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PptxGenJS = (await import('pptxgenjs')).default;
const JSZip     = (await import('jszip')).default;

const pptx = new PptxGenJS();
pptx.layout = 'LAYOUT_WIDE';
pptx.title  = 'שגרה בעת מלחמה';

// ── Palette (light & calming) ─────────────────────────────────────────
const C = {
  blue:    '4a90d9', teal:   '3a9c8f', sage:   '6aaa72',
  lavend:  '9575cd', peach:  'e8875a',
  text:    '263238', mid:    '455a64', light:  '78909c',
  white:   'ffffff', bgBlue: 'e3f0fc', bgGreen:'e8f5e9', bgLav:  'ede7f6',
};

// ── Helpers ───────────────────────────────────────────────────────────
const T = (o) => ({ fontFace:'Arial', rtlMode:true, ...o });
const bar = (s, y, c) => s.addShape(pptx.ShapeType.rect, { x:0, y, w:'100%', h:0.07, fill:{color:c}, line:{color:c,width:0} });
const shadow = { type:'outer', color:'aaaaaa', blur:5, offset:2, angle:45, transparency:75 };

function card(s, x, y, w, h, bg, border) {
  s.addShape(pptx.ShapeType.roundRect, { x, y, w, h, fill:{color:bg}, line:{color:border,width:1.5}, shadow });
}

// ══════════════════════════════════════════════════════════════════════
// SLIDE 1 — Title (background image)
// ══════════════════════════════════════════════════════════════════════
{
  const s = pptx.addSlide();
  s.transition = { type:'fade', speed:'slow' };

  // Background image + soft white overlay
  s.addImage({ path:'https://picsum.photos/seed/peaceful99/1333/750', x:0, y:0, w:13.33, h:7.5 });
  s.addShape(pptx.ShapeType.rect, { x:0, y:0, w:'100%', h:'100%', fill:{color:'ffffff', transparency:35}, line:{color:'ffffff',width:0} });

  bar(s, 0, C.blue);
  bar(s, 7.43, C.teal);

  s.addText('שגרה בעת מלחמה', T({
    x:0.5, y:1.6, w:12.3, h:1.8, fontSize:56, bold:true, color:C.text, align:'center',
    shadow:{type:'outer',color:'aaaaaa',blur:10,offset:3,angle:45,transparency:55},
  }));

  s.addText('כיצד לשמור על עצמנו ולהפחית סטרס', T({
    x:0.5, y:3.5, w:12.3, h:0.8, fontSize:26, color:C.blue, align:'center',
  }));

  s.addShape(pptx.ShapeType.line, { x:3.5, y:4.42, w:6.3, h:0, line:{color:C.teal,width:2} });

  s.addText('🧘  שינה  |  🚶  תנועה  |  🤝  קשרים  |  🫁  נשימה', T({
    x:0.5, y:4.65, w:12.3, h:0.65, fontSize:18, color:C.mid, align:'center',
  }));
}

// ══════════════════════════════════════════════════════════════════════
// SLIDE 2 — What Happens (3 big cards + image)
// ══════════════════════════════════════════════════════════════════════
{
  const s = pptx.addSlide();
  s.transition = { type:'push', speed:'med' };

  s.addShape(pptx.ShapeType.rect, { x:0, y:0, w:'100%', h:'100%', fill:{color:C.bgBlue}, line:{color:C.bgBlue,width:0} });

  // Right-side image
  s.addImage({ path:'https://picsum.photos/seed/worried11/520/520', x:7.65, y:0.95, w:5.2, h:5.5 });

  bar(s, 0, C.blue);
  s.addText('מה קורה לנו?', T({ x:0.4, y:0.15, w:12.3, h:0.75, fontSize:36, bold:true, color:C.text, align:'right' }));

  const items = [
    { icon:'⚡', title:'גוף על כוננות',   desc:'הלב דופק מהר, נשימה קצרה,\nהגוף מוכן לסכנה תמיד.' },
    { icon:'🧠', title:'ראש בעומס',       desc:'קשה להתרכז, לזכור,\nהחרדה תופסת הכל.' },
    { icon:'😮‍💨', title:'שינה מופרעת',   desc:'קושי להירדם, יקיצות, סיוטים.\nהגוף לא מצליח לנוח.' },
  ];

  items.forEach((item, i) => {
    const y = 1.15 + i * 1.9;
    card(s, 0.4, y, 6.95, 1.68, C.white, C.blue);
    s.addText(item.icon, { x:0.5, y:y+0.38, w:0.85, h:0.85, fontSize:28, align:'center' });
    s.addText(item.title, T({ x:1.45, y:y+0.1,  w:5.7, h:0.6,  fontSize:22, bold:true, color:C.text, align:'right' }));
    s.addText(item.desc,  T({ x:1.45, y:y+0.72, w:5.7, h:0.85, fontSize:15, color:C.mid,  align:'right' }));
  });
}

// ══════════════════════════════════════════════════════════════════════
// SLIDE 3 — Routine & Sleep (image left + tips right)
// ══════════════════════════════════════════════════════════════════════
{
  const s = pptx.addSlide();
  s.transition = { type:'fade', speed:'med' };

  s.addShape(pptx.ShapeType.rect, { x:0, y:0, w:'100%', h:'100%', fill:{color:C.bgGreen}, line:{color:C.bgGreen,width:0} });
  s.addImage({ path:'https://picsum.photos/seed/morning44/500/600', x:0.3, y:0.95, w:4.8, h:5.8 });

  bar(s, 0, C.sage);
  s.addText('שגרה ושינה', T({ x:0.5, y:0.12, w:12.3, h:0.75, fontSize:36, bold:true, color:C.text, align:'right' }));

  const tips = [
    { icon:'☀️', t:'קום בשעה קבועה',    d:'גם בשבת — הגוף אוהב סדר.' },
    { icon:'📵', t:'זמן ללא מסכים',     d:'שעתיים ביום — ללא חדשות.' },
    { icon:'🌙', t:'טקס לפני שינה',     d:'תה + קריאה + נשימות עמוקות.' },
    { icon:'✍️', t:'יומן דאגות',        d:'כתוב מה מטריד — ואז סגור.' },
  ];

  tips.forEach((tip, i) => {
    const y = 1.0 + i * 1.62;
    card(s, 5.4, y, 7.55, 1.38, C.white, C.sage);
    s.addText(tip.icon, { x:5.5, y:y+0.35, w:0.7, h:0.7, fontSize:24, align:'center' });
    s.addText(tip.t,  T({ x:6.3, y:y+0.1,  w:6.4, h:0.5,  fontSize:20, bold:true, color:C.text, align:'right' }));
    s.addText(tip.d,  T({ x:6.3, y:y+0.62, w:6.4, h:0.6,  fontSize:15, color:C.mid,  align:'right' }));
  });
}

// ══════════════════════════════════════════════════════════════════════
// SLIDE 4 — Breathing + ONE Video
// ══════════════════════════════════════════════════════════════════════
{
  const s = pptx.addSlide();
  s.transition = { type:'fade', speed:'slow' };

  s.addShape(pptx.ShapeType.rect, { x:0, y:0, w:'100%', h:'100%', fill:{color:C.bgLav}, line:{color:C.bgLav,width:0} });

  bar(s, 0, C.lavend);
  s.addText('נשימות ומיינדפולנס', T({ x:0.5, y:0.12, w:12.3, h:0.75, fontSize:36, bold:true, color:C.text, align:'right' }));

  // Breathing circles (left)
  [{ r:2.8, tr:85 }, { r:2.2, tr:75 }, { r:1.55, tr:60 }].forEach(({ r, tr }) =>
    s.addShape(pptx.ShapeType.ellipse, { x:0.5+(2.8-r), y:1.1+(2.8-r), w:r*2, h:r*2, fill:{color:C.lavend,transparency:tr}, line:{color:C.lavend,width:0,transparency:100} })
  );
  s.addText('נשימת קופסה\n4-4-4-4', T({ x:0.5, y:3.3, w:5.6, h:1.4, fontSize:22, bold:true, color:'4a148c', align:'center' }));

  // Steps (right)
  ['1️⃣  שאיפה דרך האף — 4 שניות',
   '2️⃣  עצירה — 4 שניות',
   '3️⃣  נשיפה דרך הפה — 4 שניות',
   '4️⃣  עצירה — 4 שניות',
  ].forEach((step, i) => {
    card(s, 6.5, 1.15 + i * 1.3, 6.5, 1.12, C.white, C.lavend);
    s.addText(step, T({ x:6.65, y:1.42 + i * 1.3, w:6.2, h:0.6, fontSize:20, color:C.text, align:'right' }));
  });

  // Single video button
  const url = 'https://www.youtube.com/watch?v=tybOi4hjZFQ';
  s.addShape(pptx.ShapeType.roundRect, { x:6.5, y:6.55, w:6.5, h:0.7, fill:{color:C.lavend,transparency:60}, line:{color:C.lavend,width:2}, hyperlink:{url} });
  s.addText('▶  לחץ לסרטון מודרך — נשימת קופסה', T({ x:6.5, y:6.55, w:6.5, h:0.7, fontSize:16, bold:true, color:'4a148c', align:'center', hyperlink:{url} }));
}

// ══════════════════════════════════════════════════════════════════════
// SLIDE 5 — Movement & Social (bottom image)
// ══════════════════════════════════════════════════════════════════════
{
  const s = pptx.addSlide();
  s.transition = { type:'push', speed:'med' };

  s.addShape(pptx.ShapeType.rect, { x:0, y:0, w:'100%', h:'100%', fill:{color:'fff8f2'}, line:{color:'fff8f2',width:0} });
  s.addImage({ path:'https://picsum.photos/seed/walk55/1333/320', x:0, y:4.4, w:13.33, h:3.1 });
  s.addShape(pptx.ShapeType.rect, { x:0, y:4.4, w:'100%', h:3.1, fill:{color:'ffffff',transparency:45}, line:{color:'ffffff',width:0} });

  bar(s, 0, C.peach);
  s.addText('גוף ונפש', T({ x:0.5, y:0.12, w:12.3, h:0.75, fontSize:36, bold:true, color:C.text, align:'right' }));

  const items = [
    { icon:'🚶', t:'30 דקות הליכה', d:'מוריד קורטיזול ב-26%' },
    { icon:'💃', t:'ריקוד וצחוק',   d:'הכי טוב לשחרור רגשי' },
    { icon:'📞', t:'שיחה עם חבר',  d:'10 דקות = פחות חרדה' },
    { icon:'🤲', t:'עזרה לאחרים',  d:'משמעות ושייכות מגנות' },
  ];

  items.forEach((item, i) => {
    const x = 0.35 + i * 3.25;
    card(s, x, 1.0, 3.0, 2.5, C.white, C.peach);
    s.addText(item.icon, { x, y:1.12, w:3.0, h:0.85, fontSize:34, align:'center' });
    s.addText(item.t,  T({ x:x+0.1, y:1.97, w:2.8, h:0.6,  fontSize:17, bold:true, color:C.text, align:'center' }));
    s.addText(item.d,  T({ x:x+0.1, y:2.57, w:2.8, h:0.6,  fontSize:14, color:C.mid,  align:'center' }));
  });

  s.addText('אפילו שינוי קטן בשגרה — עושה הבדל גדול!', T({
    x:0.5, y:3.72, w:12.3, h:0.62, fontSize:20, bold:true, color:C.peach, align:'center', italic:true,
  }));
}

// ══════════════════════════════════════════════════════════════════════
// SLIDE 6 — Summary (clean, big text)
// ══════════════════════════════════════════════════════════════════════
{
  const s = pptx.addSlide();
  s.transition = { type:'fade', speed:'slow' };

  s.addShape(pptx.ShapeType.rect, { x:0, y:0, w:'100%', h:'100%', fill:{color:C.bgBlue}, line:{color:C.bgBlue,width:0} });

  // Decorative circles
  s.addShape(pptx.ShapeType.ellipse, { x:-1, y:-1, w:4, h:4, fill:{color:C.blue,transparency:85}, line:{color:C.blue,width:0,transparency:100} });
  s.addShape(pptx.ShapeType.ellipse, { x:10.5, y:4.5, w:4.5, h:4.5, fill:{color:C.teal,transparency:88}, line:{color:C.teal,width:0,transparency:100} });

  bar(s, 0, C.blue);
  s.addText('לזכור:', T({ x:0.5, y:0.18, w:12.3, h:0.8, fontSize:38, bold:true, color:C.blue, align:'right' }));

  [
    { n:'1', icon:'📅', t:'שמור שגרה קבועה' },
    { n:'2', icon:'🫁', t:'תנשום עמוק' },
    { n:'3', icon:'🚶', t:'תזוז כל יום' },
    { n:'4', icon:'🤝', t:'תתחבר לאנשים' },
    { n:'5', icon:'📵', t:'הגבל חדשות' },
    { n:'6', icon:'💙', t:'בקש עזרה' },
  ].forEach((item, i) => {
    const col = i < 3 ? 0 : 1;
    const row = i % 3;
    const x = col === 0 ? 6.6 : 0.4;
    const y = 1.15 + row * 1.72;
    card(s, x, y, 5.9, 1.5, C.white, C.blue);
    s.addText(item.icon, { x:x+5.13, y:y+0.45, w:0.55, h:0.55, fontSize:20, align:'center' });
    s.addText(item.t, T({ x:x+0.2, y:y+0.45, w:4.75, h:0.65, fontSize:26, bold:true, color:C.text, align:'right' }));
  });

  card(s, 0.4, 6.14, 12.3, 0.9, C.bgBlue, C.blue);
  s.addText('קו חירום: 1201  |  נט"ל (טראומה): 1800-363-363', T({
    x:0.6, y:6.25, w:12.0, h:0.68, fontSize:16, bold:true, color:'1a237e', align:'center',
  }));
}

// ══════════════════════════════════════════════════════════════════════
// Save initial PPTX
// ══════════════════════════════════════════════════════════════════════
const outPath = path.join(__dirname, 'שגרה_בעת_מלחמה.pptx');
await pptx.writeFile({ fileName: outPath });
console.log('Initial PPTX saved. Adding animations...');

// ══════════════════════════════════════════════════════════════════════
// POST-PROCESS: Inject fade-in animations via jszip
// ══════════════════════════════════════════════════════════════════════
function buildTimingXml(shapeIds) {
  if (!shapeIds.length) return '';
  let cId = 200;
  const nxt = () => cId++;

  const pars = shapeIds.map((spId, grp) => {
    const [a, b, c, d] = [nxt(), nxt(), nxt(), nxt()];
    return `
      <p:par>
        <p:cTn id="${a}" fill="hold">
          <p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>
          <p:childTnLst>
            <p:par>
              <p:cTn id="${b}" fill="hold">
                <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                <p:childTnLst>
                  <p:par>
                    <p:cTn id="${c}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" grpId="${grp}" nodeType="clickEffect">
                      <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                      <p:childTnLst>
                        <p:animEffect transition="in" filter="fade">
                          <p:cBhvr>
                            <p:cTn id="${d}" dur="600" fill="hold"/>
                            <p:tgtEl><p:spTgt spid="${spId}"/></p:tgtEl>
                          </p:cBhvr>
                        </p:animEffect>
                      </p:childTnLst>
                    </p:cTn>
                  </p:par>
                </p:childTnLst>
              </p:cTn>
            </p:par>
          </p:childTnLst>
        </p:cTn>
      </p:par>`;
  }).join('');

  const builds = shapeIds.map((spId, i) => `<p:bldP spid="${spId}" grpId="${i}"/>`).join('');

  return `
  <p:timing>
    <p:tnLst>
      <p:par>
        <p:cTn id="1" dur="indefinite" restart="whenNotActive" nodeType="tmRoot">
          <p:childTnLst>
            <p:seq concurrent="1" nextAc="seek">
              <p:cTn id="2" dur="indefinite" nodeType="mainSeq">
                <p:childTnLst>${pars}</p:childTnLst>
              </p:cTn>
              <p:prevCondLst>
                <p:cond evt="onPrevClick" delay="0"><p:tn/></p:cond>
              </p:prevCondLst>
            </p:seq>
          </p:childTnLst>
        </p:cTn>
      </p:par>
    </p:tnLst>
    <p:bldLst>${builds}</p:bldLst>
  </p:timing>`;
}

const zipBuf = fs.readFileSync(outPath);
const zip = await JSZip.loadAsync(zipBuf);

// Number of background shapes to skip per slide
// (image + overlay = 2, or just bg rect = 1)
const skipMap = { 1: 3, 2: 3, 3: 3, 4: 2, 5: 4, 6: 3 };

for (let slideNum = 1; slideNum <= 6; slideNum++) {
  const slidePath = `ppt/slides/slide${slideNum}.xml`;
  const slideFile = zip.file(slidePath);
  if (!slideFile) continue;

  let xml = await slideFile.async('string');
  if (xml.includes('<p:timing>')) continue; // skip if already has timing

  // Collect all shape/picture IDs
  const ids = [...xml.matchAll(/<p:cNvPr[^>]* id="(\d+)"/g)].map(m => +m[1]);
  const skip = skipMap[slideNum] ?? 2;
  const animIds = ids.slice(skip);

  if (!animIds.length) continue;

  const timing = buildTimingXml(animIds);
  xml = xml.replace('</p:sld>', timing + '</p:sld>');
  zip.file(slidePath, xml);
  console.log(`  Slide ${slideNum}: animated ${animIds.length} elements (IDs: ${animIds.join(', ')})`);
}

const finalBuf = await zip.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' });
fs.writeFileSync(outPath, finalBuf);
console.log(`\nDone! ${outPath}`);
