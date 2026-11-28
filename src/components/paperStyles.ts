// Styles for the printed paper. Kept in one place so the screen preview,
// the browser's Print / Save as PDF, and the downloaded file all look the same.
export const PAPER_CSS = `
.paper{background:#fff;color:#111;font:15.5px/1.5 Tinos,"Times New Roman",serif;padding:clamp(18px,4vw,44px);max-width:860px;width:100%;margin:0 auto}
.paper *{box-sizing:border-box}
.paper .p-school{text-align:center;font-size:23px;font-weight:700;margin:0}
.paper .p-ur{text-align:center;font-family:"Noto Nastaliq Urdu",serif;direction:rtl;font-size:19px;line-height:2.1;margin:0}
.paper .p-test{text-align:center;margin:2px 0 10px;font-size:17px}
.paper .p-meta{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px 14px;border-top:2px solid #111;border-bottom:1px solid #111;padding:7px 0;font-size:14.5px}
.paper .p-fill{display:grid;grid-template-columns:2fr 1fr 1fr;gap:4px 14px;padding:10px 0 2px;font-size:14.5px}
.paper .p-part{display:flex;justify-content:space-between;flex-wrap:wrap;gap:4px 12px;margin:18px 0 4px;padding:5px 10px;background:#f1f1ee;border:1px solid #bbb;font-weight:700;font-size:15px}
.paper .p-part span{font-weight:400}
.paper .p-q{display:flex;justify-content:space-between;gap:12px;font-weight:700;margin:14px 0 6px}
.paper .p-q .mk{font-weight:700;white-space:nowrap}
.paper ol{margin:0;padding-left:2.2em}
.paper ol.roman{list-style:lower-roman}
.paper li{margin:0 0 9px;padding-left:4px}
.paper .opts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:2px 12px;margin-top:2px}
.paper .row{display:flex;gap:10px;align-items:flex-start;justify-content:space-between}
.paper .row>.txt{flex:1}
.paper .long{margin:12px 0 4px}
.paper .long .lhead{font-weight:700}
.paper .lpart{display:grid;grid-template-columns:2em 1fr auto auto;gap:8px;align-items:start;margin:6px 0 6px 1.2em}
.paper .lpart .mk{white-space:nowrap;font-weight:700}
.paper .qtag{display:inline-block;font:600 11.5px/1.4 "Hanken Grotesk",sans-serif;color:#7a4a00;background:#fff3d6;border:1px solid #f0d9a6;border-radius:6px;padding:0 6px;margin-left:4px;vertical-align:1px}
.paper .missing{display:block;border:1px dashed #b9b9b9;color:#777;font-style:italic;padding:2px 8px;border-radius:4px;font-size:14px}
.paper .p-note{font-size:13px;margin:6px 0 0;font-style:italic}
.paper .break{break-before:page;page-break-before:always}
.paper .ans-mcq{display:grid;grid-template-columns:repeat(auto-fill,minmax(4.5em,1fr));gap:6px;margin:6px 0 12px}
.paper .ans-mcq span{border:1px solid #bbb;border-radius:4px;text-align:center;padding:3px}
.paper .ans li{margin-bottom:6px}
@media (max-width:640px){.paper .p-meta{grid-template-columns:repeat(2,minmax(0,1fr))}.paper .p-fill{grid-template-columns:1fr 1fr}.paper .opts{grid-template-columns:repeat(2,minmax(0,1fr))}.paper .lpart{grid-template-columns:2em 1fr auto}}
@media print{.paper{padding:0;max-width:none;font-size:12.5px;line-height:1.35}.paper .p-school{font-size:19px}.paper .p-ur{font-size:16px;line-height:1.9}.paper .p-test{font-size:14px;margin-bottom:6px}.paper .p-meta,.paper .p-fill{font-size:12.5px;padding-block:4px}.paper .p-part{margin:10px 0 2px;padding:3px 8px;font-size:13px}.paper .p-q{margin:8px 0 4px}.paper li{margin-bottom:4px}.paper .long{break-inside:avoid;page-break-inside:avoid}.paper .lpart{margin:3px 0 3px 1.2em}.paper .ans-mcq{margin:4px 0 8px}.no-print{display:none!important}@page{size:A4;margin:11mm}}
`;
