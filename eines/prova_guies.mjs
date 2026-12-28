// Clica tots els passos de totes les guies a 360 px (Chrome ocult): desbordaments, imatges, botons i «saltar». node eines/prova_guies.mjs [guia:pas…  desa captures a $FOTOS]
import { spawn } from "node:child_process"; import fs from "node:fs"; import os from "node:os"; import path from "node:path"; import { pathToFileURL } from "node:url";
const PORT = 9397, dir = fs.mkdtempSync(path.join(os.tmpdir(), "prova-")), dorm = (ms) => new Promise((r) => setTimeout(r, ms));
const ch = spawn("C:/Program Files/Google/Chrome/Application/chrome.exe", ["--headless=new", `--remote-debugging-port=${PORT}`, `--user-data-dir=${dir}`, "--allow-file-access-from-files", "--no-first-run", "--hide-scrollbars", "about:blank"], { stdio: "ignore" });
let pag; for (let i = 0; i < 40 && !pag; i++) { await dorm(300); try { pag = (await (await fetch(`http://127.0.0.1:${PORT}/json`)).json()).find((q) => q.type === "page"); } catch { /* arrenca */ } }
const ws = new WebSocket(pag.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r)); let id = 0; const pend = new Map();
ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id) { pend.get(d.id)(d.result ?? { error: d.error }); pend.delete(d.id); } };
const cmd = (method, params = {}) => new Promise((ok) => { pend.set(++id, ok); ws.send(JSON.stringify({ id, method, params })); });
const js = async (e) => { const r = await cmd("Runtime.evaluate", { expression: e, awaitPromise: true, returnByValue: true }); return r.exceptionDetails ? "ERROR " + r.exceptionDetails.exception?.description?.slice(0, 200) : r.result.value; };
await cmd("Page.enable"); await cmd("Emulation.setDeviceMetricsOverride", { width: 360, height: 740, deviceScaleFactor: 1.5, mobile: true });
const fotos = process.argv.slice(2); let mal = 0;
for (const g of fs.readdirSync("guias", { withFileTypes: true }).filter((d) => d.isDirectory()).map((d) => d.name)) {
  if (fotos.length && !fotos.some((f) => f.startsWith(g + ":"))) continue;
  await cmd("Page.navigate", { url: pathToFileURL(`guias/${g}/index.html`).href }); await dorm(500);
  const r = await js(`(async()=>{const o=[],W=innerWidth,P=[...document.querySelectorAll('.paso')],vis=e=>e.getClientRects().length>0;localStorage.clear();
    document.querySelectorAll('details').forEach(d=>d.open=true);document.querySelectorAll('img').forEach(i=>i.loading='eager');await Promise.all([...document.images].filter(i=>i.src).map(i=>i.decode().catch(()=>o.push('imatge '+i.src))));
    const mira=n=>{if(document.documentElement.scrollWidth>W)o.push(n+' desborda');for(const e of document.querySelectorAll('main *')){if(!vis(e)||e.closest('pre'))continue;const q=e.getBoundingClientRect();if(q.right>W+1&&!e.classList.contains('vh')&&!e.closest('.vh')){o.push(n+' surt '+e.tagName+'.'+e.className);break}}};
    mira('inici');document.querySelector('.empezar').click();
    for(let i=0;i<P.length;i++){if(!vis(P[i])||P.filter(vis).length!==1)o.push('pas '+(i+1)+' no es veu');mira('pas '+(i+1));const s=P[i].querySelector('.salta');if(s){const d=i+ +s.dataset.n;s.click();if(!vis(P[d]))o.push('saltar falla');P[d].querySelector('.atras').click();for(let k=d-1;k>i;k--)P[k].querySelector('.atras').click();if(!vis(P[i]))o.push('enrere falla')}
      const a=P[i].querySelector('.amp');if(a){a.click();if(!document.querySelector('#lupa').open)o.push('lupa');document.querySelector('.tanca').click()}P[i].querySelector('.sig').click()}
    if(!vis(document.querySelector('#fin')))o.push('sense final');mira('final');return P.length+' passos '+(o.length?'✗ '+o.join(' | '):'bé')})()`);
  if (!/bé$/.test(r)) mal++; console.log(g, r);
  for (const f of fotos.filter((x) => x.startsWith(g + ":"))) { const n = parseInt(f.split(":")[1]); await js(`localStorage.setItem('guia-${g}',${n})`); await cmd("Page.navigate", { url: pathToFileURL(`guias/${g}/index.html`).href }); await dorm(500);
    await js(`(async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');${f.includes("+") ? "document.querySelectorAll('.op,.ay').forEach(d=>d.open=true);" : ""}await new Promise(r=>setTimeout(r,400))})()`); const alt = Math.min(await js("document.documentElement.scrollHeight"), 3600);
    const im = await cmd("Page.captureScreenshot", { format: "png", captureBeyondViewport: true, clip: { x: 0, y: 0, width: 360, height: alt, scale: 1 } }); fs.writeFileSync(`${process.env.FOTOS}/p_${g}_${n}.png`, Buffer.from(im.data, "base64")); }
}
ws.close(); ch.kill(); console.log(mal ? `${mal} guies amb problemes` : "TOT BÉ"); process.exit(mal ? 1 : 0);
