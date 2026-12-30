// Styles for the printed paper. Kept in one place so the screen preview, the browser's Print,
// the PDF and the downloaded file all look the same. (".paper.paper" in print gives the same weight as ".paper.pdfmode",
// so print and PDF lay out the same, e.g. the Urdu line height.) Print and PDF sizes follow --fs (page setup).
const PRINT_RULES = (root: string) => `
${root}{padding:0;max-width:none;font-size:var(--fs,12.5px);line-height:1.3}
${root} .p-school{font-size:1.52em}
${root} .p-ur{font-size:1.28em;line-height:1.9}
${root} .p-test{font-size:1.12em;margin-bottom:4px}
${root} .p-meta,${root} .p-fill{font-size:1em;padding-block:4px}
${root} .p-part{margin:10px 0 2px;padding:3px 8px;font-size:1.04em}
${root} .p-q{margin:6px 0 3px}
${root} li{margin-bottom:2px}
${root} .lpart{margin:3px 0 3px 1.2em}
${root} .ans-mcq{margin:4px 0 8px}
${root} .ur{line-height:2}
${root} .pobj{font-size:calc(1em * var(--ko,1))}
${root} .psubj{font-size:calc(1em * var(--ks,1))}
`;

export const PAPER_CSS = `
.paper{background:#fff;color:#000;font:500 15.5px/1.5 "Noto Serif",Tinos,"Times New Roman","Noto Nastaliq Urdu",serif;padding:clamp(18px,4vw,44px);max-width:860px;width:100%;margin:0 auto}
.paper *{box-sizing:border-box}
.paper .p-school{text-align:center;font-size:1.48em;font-weight:700;margin:0}
.paper .p-ur{text-align:center;font-family:"Noto Nastaliq Urdu",serif;direction:rtl;font-size:1.23em;line-height:2.1;margin:0}
.paper .p-test{text-align:center;margin:2px 0 10px;font-size:1.1em}
.paper .p-meta{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px 14px;border-top:2px solid #111;border-bottom:1px solid #111;padding:7px 0;font-size:.94em}
.paper .p-fill{display:grid;grid-template-columns:2fr 1fr 1fr;gap:4px 14px;padding:10px 0 2px;font-size:.94em}
.paper .p-part{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:4px 12px;margin:18px 0 4px;padding:5px 10px;background:#fff;border:1.5px solid #000;font-weight:700;font-size:.97em}
.paper .p-part>span:last-child{font-weight:400}
.paper .p-q{display:flex;justify-content:space-between;align-items:baseline;gap:12px;font-weight:700;margin:14px 0 6px}
.paper .p-q>span:first-child{flex:1}
.paper .p-q.sub{margin-top:-4px}
.paper .p-q .mk{font-weight:700;white-space:nowrap}
.paper .p-colb{margin:.2em 0 .5em 1.6em}  /* Column B of a match-the-columns block (Balochistan Pakistan Studies 12) */
.paper .p-q .mk.wrap{white-space:normal;text-align:right;max-width:72%}  /* several long-question choice rules (Balochistan 11 computer: four "1 of 2" pairs) */
.paper ol{margin:0;padding:0;list-style:none}
.paper li{margin:0 0 9px;display:flex;gap:.45em;align-items:baseline}
.paper li>.qn{flex:none;min-width:2.4em;text-align:end}
.paper li>.row,.paper li>bdi{flex:1;min-width:0}
.paper ol.cols2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:18px}
.paper ol.cols2>li.wide{grid-column:1/-1}
.paper ol.grid4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));column-gap:14px}
.paper ol.rtl .txt{font-family:"Noto Nastaliq Urdu",serif;line-height:2.1}
.paper .stanza{white-space:pre-line;text-align:center;margin:4px 0}
.paper .block{white-space:pre-line;margin:4px 0;text-align:justify}
.paper .stanza.sher{line-height:2.3;margin:0}
.paper .arb{font-family:Amiri,"Traditional Arabic",serif;font-size:1.15em;line-height:1.9}
.paper .or,.paper .center{text-align:center;font-weight:700;margin:4px 0}
.paper .p-q.center{justify-content:center}
.paper .alt{margin-top:8px}
.paper .opts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:2px 12px;margin-top:2px}
.paper .row{display:flex;gap:10px;align-items:flex-start;justify-content:space-between}
.paper .row>.txt{flex:1}
.paper .long{margin:12px 0 4px}
.paper .long .lhead{font-weight:700;display:flex;justify-content:space-between;gap:8px}
.paper .lpart{display:grid;grid-template-columns:2.4em 1fr auto auto;gap:8px;align-items:start;margin-block:6px;margin-inline:1.2em 0}
.paper .lpart .mk{white-space:nowrap;font-weight:700}
.paper .qtag{display:inline-block;font:600 11.5px/1.4 "Hanken Grotesk",sans-serif;color:#7a4a00;background:#fff3d6;border:1px solid #f0d9a6;border-radius:6px;padding:0 6px;margin-inline-start:4px;vertical-align:1px;direction:ltr}
.paper .missing{display:block;border:1px dashed #b9b9b9;color:#777;font-style:italic;padding:2px 8px;border-radius:4px;font-size:.9em}
.paper .p-note{font-size:.84em;margin:6px 0 0;font-style:italic}
.paper .break{break-before:page;page-break-before:always}
.paper .ans-mcq{display:grid;grid-template-columns:repeat(auto-fill,minmax(4.5em,1fr));gap:6px;margin:6px 0 12px}
.paper .ans-mcq span{border:1px solid #bbb;border-radius:4px;text-align:center;padding:3px}
.paper .ans li{margin-bottom:6px}
.paper .ur{font-family:"Noto Nastaliq Urdu",serif;direction:rtl;line-height:2.15;font-size:1em;font-style:normal}
.paper div.ur{text-align:right;display:block}
.paper .ur bdi.m,.paper bdi.m{font-family:"Noto Serif",Tinos,"Times New Roman",serif;unicode-bidi:isolate}
.paper .dual{display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:2px 16px}
.paper.lang-ur{font-family:"Noto Nastaliq Urdu","Noto Serif",Tinos,serif;line-height:2.1}
.paper.lang-ur bdi[dir=ltr],.paper.lang-ur .mk,.paper.lang-ur .p-school{font-family:"Noto Serif",Tinos,"Times New Roman",serif}
.paper .p-meta .ur,.paper .p-fill .ur{line-height:1.5}
.paper.lang-ur .p-q,.paper.lang-ur .p-part{font-weight:700}
.paper.lang-ur .p-note{font-style:normal}
.paper.lang-ur ol li .txt{line-height:2.45}
.paper.lang-ur .opts{margin-top:6px}
.paper.lang-ur li>.qn{font-family:"Noto Serif",Tinos,"Times New Roman",serif}
.paper.lang-both .opts>span .ur{display:block;text-align:left}
.paper .bi{display:inline-flex;width:100%;justify-content:space-between;align-items:baseline;gap:4px 18px;vertical-align:baseline}
.paper .bi>.en{flex:1 1 50%}
.paper .bi>.ur{flex:1 1 46%;text-align:right;line-height:1.85}
@media (max-width:640px){.paper .p-meta{grid-template-columns:repeat(2,minmax(0,1fr))}.paper .p-fill{grid-template-columns:1fr 1fr}.paper .opts{grid-template-columns:repeat(2,minmax(0,1fr))}.paper ol.cols2{grid-template-columns:1fr}.paper ol.grid4{grid-template-columns:1fr 1fr}.paper .lpart{grid-template-columns:2.4em 1fr auto}}
@media print{${PRINT_RULES(".paper.paper")}.paper .long{break-inside:avoid;page-break-inside:avoid}.no-print{display:none!important}}
${PRINT_RULES(".paper.pdfmode")}
.paper.pdfmode .no-print{display:none!important}
`;
