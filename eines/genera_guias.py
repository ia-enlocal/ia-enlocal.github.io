# Genera una pàgina per guia a guias/<id>/index.html. Ús: python eines/genera_guias.py
# Afegir una guia = afegir-la a eines/guias_datos.py i a l'array G de guias/index.html, i tornar a generar.
import html, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from guias_datos import GUIAS
A = pathlib.Path(__file__).resolve().parent.parent
E = html.escape
IG = "https://www.instagram.com/ia.enlocal/"
NIVEL = {1: "Fácil", 2: "Con calma", 3: "Difícil"}
CSS = (pathlib.Path(__file__).parent / "guia.css").read_text(encoding="utf-8")
JS = (pathlib.Path(__file__).parent / "guia.js").read_text(encoding="utf-8")

def paso(i, n, p):
    t, x, enlaces, copia, ayuda = p["t"], p["x"], p.get("a", []), p.get("c", []), p.get("h")
    s = f'<section class="paso" id="paso{i}" tabindex="-1"><p class="num">Paso {i} de {n}</p><h2>{E(t)}</h2>'
    s += "".join(f"<p>{E(l)}</p>" for l in x.split("\n"))
    if copia:
        s += "".join(f'<div class="cop"><p class="et">{E(l)}</p><pre tabindex="0">{E(c)}</pre><button type="button" class="b2 copiar">Copiar</button></div>' for l, c in copia)
    if enlaces:
        s += '<div class="enl">' + "".join(f'<a class="b2" href="{E(u)}" target="_blank" rel="noopener">{E(l)} <span aria-hidden="true">↗</span></a>' for l, u in enlaces) + "</div>"
    if ayuda:
        s += f'<details><summary>No me sale</summary><p>{E(ayuda)}</p></details>'
    fin = "¡Hecho! Terminar" if i == n else "Hecho, siguiente"
    s += '<div class="nav">' + ('<button type="button" class="atras">Atrás</button>' if i > 1 else "") + f'<button type="button" class="b1 sig">{fin}</button></div></section>'
    return s

def tarjeta(g):
    return f'<a class="otra" href="../{g["id"]}/"><img src="../../img/guias/{g["id"]}.webp?v=2" alt="" width="540" height="810" loading="lazy"><span>{E(g["t"])}</span></a>'

for k, g in enumerate(GUIAS):
    n = len(g["pasos"])
    otras = ([o for o in GUIAS[k + 1:] + GUIAS[:k] if o["ap"] == g["ap"]] + [o for o in GUIAS if o["ap"] != g["ap"]])[:3]
    url = f'https://ia-enlocal.github.io/guias/{g["id"]}/'
    reel = f'<a class="b2" href="https://www.instagram.com/reel/{g["reel"]}/" target="_blank" rel="noopener">Ver el reel <span aria-hidden="true">↗</span></a>' if g.get("reel") else ""
    aviso = f'<p class="aviso"><strong>Antes de empezar:</strong> {E(g["ojo"])}</p>' if g.get("ojo") else ""
    pag = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(g["t"])}: guía paso a paso | ia.enlocal</title>
<meta name="description" content="{E(g["d"])}"><meta name="theme-color" content="#ff7a2b">
<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">
<meta property="og:title" content="{E(g["t"])}"><meta property="og:description" content="{E(g["d"])}">
<meta property="og:image" content="https://ia-enlocal.github.io/img/guias/{g["id"]}.webp"><link rel="icon" href="../../perfil.jpg">
<style>{CSS}</style></head>
<body data-id="{g["id"]}">
<header class="bar"><a class="yo" href="../"><img src="../../perfil.jpg" alt="" width="40" height="40"><span>Todas las guías</span></a><a class="seg" href="{IG}" target="_blank" rel="noopener">Seguir<span class="vh"> a ia.enlocal en Instagram</span></a></header>
<div class="prog" aria-hidden="true"><i></i></div>
<main>
<section class="ini" id="inicio"><img class="por" src="../../img/guias/{g["id"]}.webp?v=2" alt="" width="540" height="810">
<div><h1>{E(g["t"])}</h1><p class="d">{E(g["d"])}</p><p class="nivel n{g["n"]}">{NIVEL[g["n"]]} · {n} pasos · {E(g.get("precio", "Gratis"))}</p>
<h2 class="nec">Qué necesitas</h2><ul class="req">{"".join(f"<li>{E(r)}</li>" for r in g["req"])}</ul>{aviso}
<button type="button" class="b1 empezar">Empezar</button></div></section>
<div id="pasos">{"".join(paso(i + 1, n, p) for i, p in enumerate(g["pasos"]))}</div>
<section class="fin" id="fin" tabindex="-1"><h2>¡Lo has conseguido!</h2><p>{E(g["fin"])}</p>
<div class="follow"><img src="../../perfil.jpg" alt="" width="84" height="84"><div><h3>¿Te ha servido?</h3><p>Sígueme en Instagram: enseño a usar la IA gratis en los aparatos que ya tienes.</p></div><a class="b1" href="{IG}" target="_blank" rel="noopener">Seguir a @ia.enlocal</a></div>
<div class="enl"><button type="button" class="b2 compartir">Enviar a un amigo</button>{reel}<button type="button" class="b2 otravez">Repetir la guía</button></div>
<h3 class="mas">Sigue con otra</h3><div class="otras">{"".join(map(tarjeta, otras))}</div></section>
<aside class="tira"><p>¿Te has atascado? Sígueme y escríbeme por Instagram en qué paso estás.</p><a class="b2" href="{IG}" target="_blank" rel="noopener">Seguir y preguntar</a></aside>
</main>
<footer><p>Pasos sacados de la <a href="{E(g["of"])}" target="_blank" rel="noopener">guía oficial</a>, consultada el {g.get("fecha", "28/12/2026")}. Descarga siempre desde los enlaces oficiales. ia.enlocal no tiene relación con estas marcas.</p><a href="https://fa-cod3.github.io/privacitat-ia-enlocal/">Política de privacidad</a></footer>
<p id="voz" class="vh" role="status"></p>
<script>{JS}</script></body></html>'''
    d = A / "guias" / g["id"]; d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(pag, encoding="utf-8", newline="\n")
print(len(GUIAS), "guies generades")
