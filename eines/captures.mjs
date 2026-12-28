// Captures reals per a les guies: obre la pàgina oficial, encercla en taronja on s'ha de clicar i desa img/pasos/<nom>.webp
//   node eines/captures.mjs [nom...]      (llista: eines/captures.json). Chrome ocult amb perfil buit; s'atura si no troba el text marcat.
//   {nom,grup,url,w,h,a:«text on baixar»,m:"text"|"css:…"|[…],js,espera,fosc,lang}
import { spawn } from "node:child_process";
import fs from "node:fs"; import os from "node:os"; import path from "node:path";
const L = JSON.parse(fs.readFileSync(process.env.LLISTA ?? "eines/captures.json", "utf8")), nomes = process.argv.slice(2), PORT = +(process.env.PORT ?? 9391);
const dir = fs.mkdtempSync(path.join(os.tmpdir(), "guies-")), dorm = (ms) => new Promise((r) => setTimeout(r, ms));
const ch = spawn("C:/Program Files/Google/Chrome/Application/chrome.exe", ["--headless=new", `--remote-debugging-port=${PORT}`, `--user-data-dir=${dir}`, "--lang=es-ES", "--mute-audio", "--no-first-run", "--hide-scrollbars", "about:blank"], { stdio: "ignore" });
let pag; for (let i = 0; i < 40 && !pag; i++) { await dorm(300); try { pag = (await (await fetch(`http://127.0.0.1:${PORT}/json`)).json()).find((q) => q.type === "page"); } catch { /* arrenca */ } }
const ws = new WebSocket(pag.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r));
let id = 0; const pend = new Map();
ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id) { const [ok, ko] = pend.get(d.id); pend.delete(d.id); d.error ? ko(new Error(d.error.message)) : ok(d.result); } };
const cmd = (method, params = {}) => new Promise((ok, ko) => { const n = ++id; pend.set(n, [ok, ko]); ws.send(JSON.stringify({ id: n, method, params })); setTimeout(() => ko(new Error("temps " + method)), 40000).unref(); });
const js = async (e) => { const r = await cmd("Runtime.evaluate", { expression: e, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description ?? "js"); return r.result.value; };
// Busca un text visible (també dins de shadow DOM) i en torna l'element més petit
const AJUDA = `window.__tots=(a=document,o=[])=>{for(const e of a.querySelectorAll('*')){o.push(e);if(e.shadowRoot)__tots(e.shadowRoot,o)}return o};
window.__txt=(t,n=0)=>{if(t.startsWith('css:'))return __tots().filter(e=>e.matches(t.slice(4))&&e.getClientRects().length)[n];const net=s=>(s||'').replace(/\\s+/g,' ').trim();
const c=__tots().filter(e=>!/^(SCRIPT|STYLE|TITLE)$/.test(e.tagName)&&e.getClientRects().length&&net(e.innerText??e.textContent)===t),c2=c.length?c:__tots().filter(e=>!/^(SCRIPT|STYLE|TITLE)$/.test(e.tagName)&&e.getClientRects().length&&net(e.innerText??e.textContent).includes(t));
return c2.filter(e=>!c2.some(f=>f!==e&&e.contains(f)))[n]}`;
let mal = 0;
await cmd("Page.enable"); await cmd("Runtime.enable");
for (const s of L) {
  if (nomes.length && !nomes.includes(s.nom)) continue;
  const w = s.w ?? 820, h = s.h ?? 560; if (s.grup && process.env.GRUP && s.grup !== process.env.GRUP) continue;
  try {
    await cmd("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 2, mobile: false });
    await cmd("Emulation.setEmulatedMedia", { features: [{ name: "prefers-color-scheme", value: s.fosc ? "dark" : "light" }] });
    await cmd("Emulation.setLocaleOverride", { locale: s.lang ?? "es-ES" }).catch(() => {});
    if (!s.segueix) { await cmd("Page.navigate", { url: s.url }); await dorm(s.espera ?? 3000); }
    await js(AJUDA);
    // avisos de galetes: s'amaguen sense acceptar res
    await js(`(()=>{for(const e of [...document.querySelectorAll('body *')]){const c=getComputedStyle(e);if((c.position==='fixed'||c.position==='sticky')&&/cookie|consent|galet/i.test(e.innerText||'')&&!/^(nav|header)$/i.test(e.tagName))e.remove()}for(const e of [document.documentElement,document.body])if(getComputedStyle(e).overflow==='hidden')e.style.setProperty('overflow','auto','important')})()`);
    if (s.js) { await js(`(async()=>{const d=ms=>new Promise(r=>setTimeout(r,ms));${s.js}})()`); await dorm(s.despres ?? 1200); await js(AJUDA); }
    const ms = [].concat(s.m ?? []);
    const falten = await js(`(async()=>{document.querySelectorAll('.__m').forEach(e=>e.remove());const M=${JSON.stringify(ms)},f=[];const E=M.map(t=>{const e=__txt(t);if(!e)f.push(t);return e}).filter(Boolean);
      const A=${JSON.stringify(s.a??null)};if(A){const e=__txt(A);if(!e)f.push(A);else{e.scrollIntoView({block:'start',behavior:'instant'});await new Promise(r=>setTimeout(r,900))}}else if(E[0]&&!${!!s.quiet}){E[0].scrollIntoView({block:'center',behavior:'instant'});await new Promise(r=>setTimeout(r,500))}
      if(${s.puja ?? 0}){scrollBy(0,${s.puja ?? 0});await new Promise(r=>setTimeout(r,300))}
      E.forEach((e,i)=>{const r=e.getBoundingClientRect(),d=document.createElement('div');d.className='__m';d.style.cssText='position:fixed;z-index:2147483647;pointer-events:none;border:4px solid #ff5a00;border-radius:12px;box-shadow:0 0 0 4px #fff9;left:'+(r.left-9)+'px;top:'+(r.top-7)+'px;width:'+(r.width+18)+'px;height:'+(r.height+14)+'px';
      if(E.length>1){const b=document.createElement('b');b.textContent=i+1;b.style.cssText='position:absolute;left:-16px;top:-16px;width:30px;height:30px;border-radius:50%;background:#ff5a00;color:#fff;font:700 17px/30px Arial;text-align:center';d.append(b)}(document.querySelector('dialog[open]')??document.documentElement).append(d)});return f})()`);
    if (falten.length) { mal++; console.log(`✗ ${s.nom}: no trobo ${JSON.stringify(falten)}`); }
    await dorm(250);
    const im = await cmd("Page.captureScreenshot", { format: "webp", quality: 72 });
    fs.writeFileSync(`img/pasos/${s.nom}.webp`, Buffer.from(im.data, "base64")); console.log("·", s.nom, Math.round(im.data.length * 0.75 / 1024) + "K");
  } catch (e) { mal++; console.log(`✗ ${s.nom}: ${e.message.slice(0, 160)}`); }
}
ws.close(); ch.kill(); console.log(mal ? `${mal} per arreglar` : "FET"); process.exit(0);
