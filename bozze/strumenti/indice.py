#!/usr/bin/env python3
"""Legge bozze/indice/albero.txt e produce:
 - bozze/indice/mappa_url.csv      (materia, livello, argomento, lezione, slug proposto, stato, formato)
 - bozze/indice/anteprima.html     (indice ad albero come sulla pagina blog, file unico per l'anteprima)
Uso: python3 indice.py
"""
import sys, re, csv, json, html, unicodedata, base64, pathlib, collections

QUI = pathlib.Path(__file__).resolve().parent
R = QUI.parents[1]
D = R / "bozze" / "indice"
STOP = set("il lo la le gli i un una uno di del dello della dei degli delle e ed in a al alla alle ai con per su tra fra che cos è da dal come cosa".split())
def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"[ªº°]", "a", t)
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", t)).strip()


STOP = set("di a da in con su per tra fra il lo la i gli le un uno una e ed o che del dello della dei degli delle al allo alla ai agli alle dal dallo dalla dai dagli dalle nel nello nella nei negli nelle sul sullo sulla sui sugli sulle come cos cosa ti dice si non mai ci".split())


def senza_stop(t):
    return " ".join(w for w in t.split() if w not in STOP)


# parole che chi cerca potrebbe usare al posto di quelle del titolo (si cerca "delta", si trova il discriminante)
SINONIMI = {
    "discriminante": "delta formula risolutiva numero soluzioni", "equazion": "risolvere soluzione incognita", "disequazion": "disuguaglianza segno intervallo",
    "parabola": "conica vertice grafico", "derivat": "derivare derivazione pendenza tangente rapporto incrementale", "limit": "lim tende infinito",
    "integral": "primitiva area sotto la curva integrare", "velocita": "cinematica moto spazio tempo", "accelerazion": "cinematica moto",
    "frazion": "numeratore denominatore", "potenz": "esponente elevamento", "radical": "radice quadrata", "logaritm": "log", "esponenzial": "exp",
    "seno": "goniometria trigonometria", "coseno": "goniometria trigonometria", "tangente": "goniometria derivata", "matric": "algebra lineare righe colonne",
    "determinant": "matrice det", "autovalor": "autovettori diagonalizzare", "forza": "dinamica newton", "energia": "lavoro potenza conservazione",
    "urt": "quantita di moto impulso", "gas": "pressione temperatura termodinamica", "circuit": "corrente resistenze ohm", "campo": "elettrico magnetico",
    "studio di funzione": "grafico asintoti massimi minimi", "retta": "coefficiente angolare geometria analitica", "probabilita": "eventi caso casuale",
    "polinom": "monomi scomposizione", "scomposizion": "fattorizzare raccoglimento", "percentual": "percento proporzioni", "memorizz": "studiare studio imparare memoria",
}
LIV_SIN = {"1": "1a prima primo anno", "2": "2a seconda secondo anno", "3": "3a terza terzo anno", "4": "4a quarta quarto anno", "5": "5a quinta quinto anno"}


def chiave_lezione(z):
    n = norm(z["t"]); extra = " ".join(v for k, v in SINONIMI.items() if k in n)
    return html.escape(senza_stop(n) + " " + norm(extra))


def chiave_guida(m, l, a):
    n = norm(f'{m["nome"]} {l["nome"]} {a["nome"]}'); extra = " ".join(v for k, v in SINONIMI.items() if k in n)
    mm = re.match(r"(\d)", l["nome"]); liv = LIV_SIN.get(mm.group(1), "") + " superiori scuola" if mm and "superiore" in l["nome"] else ""
    if m["nome"] == "Università": liv += " universita universitario esame primo anno"
    return html.escape(senza_stop(n) + " " + norm(extra) + " " + norm(liv))


FORM = {"S": "Simulazione", "M": "Animazione", "G": "Grafici", "T": "Testo"}


def slug(t, maxw=7):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    w = [x for x in re.findall(r"[a-z0-9]+", t) if x not in STOP or x in ("non",)]
    return "-".join(w[:maxw])


# ------------------------------------------------------------ parsing
mat = []  # lista di materie: {nome, livelli:[{nome, argomenti:[{nome, formati, lezioni:[{t, stato}]}]}]}
cur_m = cur_l = cur_a = None
for riga in (D / "albero.txt").read_text(encoding="utf-8").splitlines():
    if not riga.strip() or riga.startswith("//"):
        continue
    if riga.startswith("### "):
        nome, _, fmt = riga[4:].partition("|")
        cur_a = {"nome": nome.strip(), "formati": [f.strip() for f in fmt.split(",") if f.strip()], "lezioni": []}
        cur_l["argomenti"].append(cur_a)
    elif riga.startswith("## "):
        if cur_m["nome"] != "Università":
            cur_l = {"nome": riga[3:].strip(), "argomenti": []}
            cur_m["livelli"].append(cur_l)
    elif riga.startswith("# "):
        titolo = riga[2:].strip()
        sogg, _, resto = titolo.partition("·")
        sogg, resto = sogg.strip(), resto.strip()
        cur_m = next((m for m in mat if m["nome"] == sogg), None)
        if cur_m is None:
            cur_m = {"nome": sogg, "livelli": []}
            mat.append(cur_m)
        if sogg == "Università":
            cur_l = {"nome": resto, "argomenti": []}
            cur_m["livelli"].append(cur_l)
    elif riga.startswith("- "):
        t = riga[2:].strip()
        stato = ""
        if t.startswith("✓"):
            stato, t = "fatta", t[1:].strip()
        elif t.startswith("~"):
            stato, t = "bozza", t[1:].strip()
        elif t.startswith("*"):
            stato, t = "prossima", t[1:].strip()
        online = "(già online)" in t
        t = t.replace("(già online)", "").strip()
        cur_a["lezioni"].append({"t": t, "stato": "online" if online else stato})

# ------------------------------------------------------------ slug univoci
SOVR = {"Il discriminante: cos'è e cosa ti dice": "discriminante-equazione-secondo-grado",
        "Come risolvere le equazioni di secondo grado": "come-risolvere-equazioni-secondo-grado",
        "Il Metodo ORBIT: perché non ti do mai la soluzione subito": "il-metodo-orbit-perche-non-ti-do-mai-la-soluzione-subito"}
visti = collections.Counter()
for m in mat:
    for l in m["livelli"]:
        for a in l["argomenti"]:
            a["slug"] = slug(a["nome"], 5)
            for z in a["lezioni"]:
                s = SOVR.get(z["t"]) or slug(z["t"])
                visti[s] += 1
                z["slug"] = s
# duplicati: aggiungi il livello
for m in mat:
    for l in m["livelli"]:
        for a in l["argomenti"]:
            for z in a["lezioni"]:
                if visti[z["slug"]] > 1:
                    z["slug"] += "-" + slug(l["nome"], 3)
dup = collections.Counter(z["slug"] for m in mat for l in m["livelli"] for a in l["argomenti"] for z in a["lezioni"])
assert max(dup.values()) == 1, [k for k, v in dup.items() if v > 1]

# ------------------------------------------------------------ CSV
with (D / "mappa_url.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["materia", "livello", "argomento_guida", "lezione", "url_proposto", "stato", "formato"])
    for m in mat:
        for l in m["livelli"]:
            for a in l["argomenti"]:
                for z in a["lezioni"]:
                    w.writerow([m["nome"], l["nome"], a["nome"], z["t"], f"/blog/{z['slug']}/", {"fatta": "approvato", "bozza": "bozza in revisione", "online": "online", "prossima": "prima ondata"}.get(z["stato"], "in programma"), "+".join(a["formati"])])

tot_l = sum(len(a["lezioni"]) for m in mat for l in m["livelli"] for a in l["argomenti"])
tot_a = sum(len(l["argomenti"]) for m in mat for l in m["livelli"])
print(f"{len(mat)} aree, {tot_a} guide, {tot_l} lezioni")
for m in mat:
    n = sum(len(a["lezioni"]) for l in m["livelli"] for a in l["argomenti"])
    print(f"  {m['nome']}: {n}")

# ------------------------------------------------------------ HTML anteprima
b64 = lambda p, mime: f"data:{mime};base64," + base64.b64encode((R / p).read_bytes()).decode()
css = (R / "assets/css/v2.css").read_text(encoding="utf-8") + (R / "assets/css/v2-blog.css").read_text(encoding="utf-8")
BASE_LEN = len(css)
css += ".arg li a{color:var(--white);border-bottom:1px solid rgba(249,167,82,.45)} .arg li a:hover{color:var(--orange-soft)}\n.arg li.cliccabile::after{content:\" \\2192\";color:var(--orange-soft)}\n"
css += """
:root{color-scheme:dark} html{background:#050B18} .reveal{opacity:1!important;transform:none!important}
.ind-hero{padding:130px 0 0;min-height:0!important} section.mat{min-height:0!important;padding:0!important} .ind-hero h1{font-family:var(--display);font-size:clamp(2rem,4.6vw,3.2rem);line-height:1.1;letter-spacing:-.02em;margin:14px 0}
.ind-hero p{color:var(--slate);max-width:640px}
.ind-stat{display:flex;gap:26px;flex-wrap:wrap;margin:22px 0 6px;font-family:var(--mono);font-size:.8rem;color:var(--slate)} .ind-stat b{color:var(--white);font-size:1.3rem;display:block;font-family:var(--display)}
.ind-tools{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin:26px 0 8px}
.ind-tools input{flex:1 1 280px;min-height:48px;border-radius:14px;border:1px solid var(--line);background:var(--glass);color:var(--white);padding:0 18px;font:inherit}
.ind-tools input:focus{outline:2px solid var(--cyan);outline-offset:2px}
.ind-tools button{min-height:48px;padding:0 18px;border-radius:14px;border:1px solid var(--line);background:var(--glass);color:var(--white);font:inherit;cursor:pointer}
.ind-tools button:hover{background:var(--glass-hover)}
#esito{font-family:var(--mono);font-size:.78rem;color:var(--slate-light);margin:4px 0 0;min-height:1.2em}
.mat{margin:34px 0 0}
.mat > h2{font-family:var(--display);font-size:1.7rem;font-weight:600;display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;margin-bottom:14px}
.mat > h2 small{font-family:var(--mono);font-size:.72rem;font-weight:400;color:var(--slate-light);letter-spacing:.04em}
details.liv{border:1px solid var(--line);border-radius:18px;background:var(--glass);margin:10px 0;overflow:hidden}
details.liv > summary{cursor:pointer;list-style:none;min-height:56px;display:flex;align-items:center;justify-content:space-between;gap:14px;padding:12px 22px;font-family:var(--display);font-weight:600;font-size:1.15rem}
details.liv > summary::-webkit-details-marker{display:none}
details.liv > summary::after{content:"+";font-family:var(--mono);color:var(--orange);font-size:1.4rem;flex:none}
details.liv[open] > summary::after{content:"\\2212"}
details.liv > summary:focus-visible{outline:2px solid var(--cyan);outline-offset:-2px}
.liv-n{font-family:var(--mono);font-size:.7rem;font-weight:400;color:var(--slate-light);margin-left:10px}
.arg-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;padding:4px 18px 20px}
.arg{border:1px solid var(--line);border-radius:14px;padding:16px 18px;background:rgba(255,255,255,.025)}
.arg h3{font-family:var(--display);font-size:1rem;font-weight:600;margin:0 0 8px;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.fm{font-family:var(--mono);font-size:.6rem;letter-spacing:.05em;text-transform:uppercase;border-radius:99px;padding:2px 8px;background:rgba(34,211,238,.1);color:var(--cyan);font-weight:400}
.arg ul{list-style:none;margin:0;padding:0}
.arg li{position:relative;padding:3px 0 3px 18px;font-size:.88rem;line-height:1.5;color:var(--slate)}
.arg li::before{content:"";position:absolute;left:3px;top:.85em;width:5px;height:5px;border-radius:50%;background:var(--slate-light)}
.arg li.fatta::before,.arg li.online::before{background:#34d399} .arg li.bozza::before{background:#FACC15} .arg li.bozza{color:var(--white)}
.tag.bozza{background:rgba(250,204,21,.14);color:#FACC15}
.arg li.prossima::before{background:var(--orange)}
.arg li.fatta,.arg li.online{color:var(--white)}
.arg li.prossima{color:var(--white)}
.tag{font-family:var(--mono);font-size:.58rem;letter-spacing:.05em;text-transform:uppercase;margin-left:8px;border-radius:99px;padding:1px 7px}
.tag.fatta,.tag.online{background:rgba(52,211,153,.14);color:#34d399}
.tag.prossima{background:rgba(242,129,29,.16);color:var(--orange-soft)}
.arg li.nasc,.arg.nasc,details.liv.nasc{display:none}
.legenda{display:flex;gap:18px;flex-wrap:wrap;font-family:var(--mono);font-size:.72rem;color:var(--slate);margin:8px 0 0}
.legenda i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:6px}
@media (max-width:760px){.arg-grid{grid-template-columns:1fr;padding:4px 12px 16px} details.liv > summary{padding:10px 16px;font-size:1.05rem}}
"""

LINKMAP = json.loads((R / "bozze" / "anteprime.json").read_text(encoding="utf-8"))   # slug -> anteprima privata già pubblicata (aggiornata a ogni nuovo post)
LINK = False   # nella pagina navigabile le lezioni che esistono davvero diventano link


def li(z):
    t = html.escape(z["t"])
    if LINK == "map" and z["slug"] in LINKMAP:
        t = f'<a href="{LINKMAP[z["slug"]]}">{t}</a>'
    elif LINK is True and (R / "blog" / z["slug"] / "index.html").exists():
        t = f'<a href="../../blog/{z["slug"]}/">{t}</a>'

    if z["stato"] == "fatta":
        t += '<span class="tag fatta">approvato</span>'
    elif z["stato"] == "online":
        t += '<span class="tag online">online</span>'
    elif z["stato"] == "bozza":
        t += '<span class="tag bozza">in revisione</span>'
    elif z["stato"] == "prossima":
        t += '<span class="tag prossima">prossima</span>'
    cl = z["stato"] + (" cliccabile" if "<a " in t else "")
    return f'<li class="{cl}" data-k="{chiave_lezione(z)}">{t}</li>'


def costruisci_sez():
    sez = []
    for i, m in enumerate(mat):
        n_m = sum(len(a["lezioni"]) for l in m["livelli"] for a in l["argomenti"])
        liv = []
        for j, l in enumerate(m["livelli"]):
            n_l = sum(len(a["lezioni"]) for a in l["argomenti"])
            args = "".join(
                f'<div class="arg" data-k="{chiave_guida(m, l, a)}"><h3>{html.escape(a["nome"])}' +
                "".join(f'<span class="fm">{FORM[f]}</span>' for f in a["formati"] if f in FORM) +
                f'</h3><ul>{"".join(li(z) for z in a["lezioni"])}</ul></div>'
                for a in l["argomenti"])
            aperto = " open" if (i == 0 and j == 1) or any(z["stato"] in ("fatta", "prossima") for a in l["argomenti"] for z in a["lezioni"]) and False else ""
            liv.append(f'<details class="liv"{aperto}><summary><span>{html.escape(l["nome"])}<span class="liv-n">{len(l["argomenti"])} guide · {n_l} lezioni</span></span></summary><div class="arg-grid">{args}</div></details>')
        sez.append(f'<section class="mat"><h2>{html.escape(m["nome"])}<small>{sum(len(l["argomenti"]) for l in m["livelli"])} guide · {n_m} lezioni</small></h2>{"".join(liv)}</section>')


    return sez


LINK = "map"
sez = costruisci_sez()
LINK = False

nav = """<header><nav><a href="https://orbitripetizioni.it/" class="brand"><img src="%s" alt="" class="brand-mark"><span class="brand-word">ORBIT</span></a>
<div class="nav-links"><a href="https://orbitripetizioni.it/#chi-sono">Chi sono</a><a href="https://orbitripetizioni.it/#materie">Materie</a><a href="https://orbitripetizioni.it/#corsi">Corsi</a><a href="https://orbitripetizioni.it/blog/" class="active">Blog</a><a href="https://wa.me/393319241103" class="nav-cta">Scrivimi</a></div></nav></header>""" % b64("assets/img/logo-mark.png", "image/png")

JS = r"""
(function(){
var q=document.getElementById('q'),es=document.getElementById('esito'),lv=[].slice.call(document.querySelectorAll('details.liv'));
function norm(t){return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[\u00aa\u00ba\u00b0]/g,'a').replace(/[^a-z0-9 ]+/g,' ').replace(/\s+/g,' ').trim();}
function stem(w){return w.length>4?w.replace(/(zioni|zione|mente|ita|ore|ori|are|ere|ire|ato|ati|ate|ata|oso|osa|i|e|o|a)$/,''):w;}
function lev(a,b){var m=a.length,n=b.length,d=[],i,j;for(i=0;i<=m;i++){d[i]=[i];}for(j=1;j<=n;j++){d[0][j]=j;}
 for(i=1;i<=m;i++){for(j=1;j<=n;j++){d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+(a.charAt(i-1)===b.charAt(j-1)?0:1));}}return d[m][n];}
function simile(t,w){
 if(/^[0-9]/.test(t)){return w.indexOf(t)===0;}
 if(w.indexOf(t)===0||(t.length>=3&&w.indexOf(t)>-1)){return true;}
 var st=stem(t),sw=stem(w);
 if(st.length>=3&&sw.length>=3&&(sw.indexOf(st)===0||st.indexOf(sw)===0)){return true;}
 if(st.length>=4&&sw.length>=4&&st.charAt(0)===sw.charAt(0)){return lev(st,sw)<=Math.floor(Math.min(st.length,sw.length)/4);}
 return false;}
function valuta(toks,modo){
 var attivo=toks.length>0,n=0;
 lv.forEach(function(d){var tot=0;
  d.querySelectorAll('.arg').forEach(function(a){var ka=a.getAttribute('data-k')||'',m=0;
   a.querySelectorAll('li').forEach(function(l){var parole=(ka+' '+(l.getAttribute('data-k')||'')).split(' ');
    var ris=toks.map(function(t){return parole.some(function(w){return w&&simile(t,w);});});
    var ok=!attivo||(modo==='tutte'?ris.every(Boolean):ris.some(Boolean));l.classList.toggle('nasc',!ok);if(ok){m++;}});
   a.classList.toggle('nasc',m===0);if(a.classList.contains('futuro')){a.hidden=!(attivo&&m>0);}tot+=m;});
  d.classList.toggle('nasc',tot===0);if(d.classList.contains('futuro')){d.hidden=!(attivo&&tot>0);}
  if(attivo&&tot>0){d.open=true;}n+=tot;});
 return n;}
var STOP=' di a da in con su per tra fra il lo la i gli le un uno una e ed o che del dello della dei degli delle al allo alla ai agli alle dal dallo dalla dai dagli dalle nel nello nella nei negli nelle sul sullo sulla sui sugli sulle come cos cosa ti dice si non mai ci ';
function filtra(){
 var toks=norm(q.value).split(' ').filter(function(w){return w&&STOP.indexOf(' '+w+' ')<0;}),n=valuta(toks,'tutte'),msg='';
 if(toks.length&&n===0){n=valuta(toks,'alcune');msg=n?'Nessuna lezione contiene tutte le parole: ti mostro quelle che ne contengono almeno una ('+n+').':'Nessun risultato. Prova con una parola sola, per esempio \u00abderivata\u00bb o \u00abequazioni\u00bb.';}
 else if(toks.length){msg=n+(n===1?' lezione trovata':' lezioni trovate');}
 es.textContent=msg;}
q.addEventListener('input',filtra);
document.getElementById('apri').addEventListener('click',function(){lv.forEach(function(d){if(!d.classList.contains('futuro')){d.open=true;}});});
document.getElementById('chiudi').addEventListener('click',function(){lv.forEach(function(d){d.open=false;});});})();
"""

pagina = f"""<title>Blog ORBIT: tutte le guide</title>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{css}</style>
<div id="mesh"><div class="blob blob-1"></div><div class="blob blob-2"></div><div class="blob blob-3"></div></div>
{nav}
<div id="smooth-content"><main>
<section class="ind-hero"><div class="wrap">
  <span class="eyebrow">Blog · Indice delle guide</span>
  <h1>Matematica e fisica, <span class="gradient-text">dalla prima superiore all'università</span>.</h1>
  <p>Guide complete e lezioni singole, spiegate con il Metodo ORBIT: prima ragioni tu, poi la regola. Scegli la materia, il livello e l'argomento.</p>
  <div class="ind-stat"><div><b>{tot_a}</b>guide complete</div><div><b>{tot_l}</b>lezioni</div><div><b>{len(mat)}</b>aree</div></div>
  <div class="ind-tools"><input id="q" type="search" placeholder="Cerca una lezione (es. derivata, discriminante, urti…)" aria-label="Cerca una lezione"><button id="apri" type="button">Apri tutto</button><button id="chiudi" type="button">Chiudi tutto</button></div>
  <div id="esito" aria-live="polite"></div>
  <div class="legenda"><span><i style="background:#34d399"></i>approvata</span><span><i style="background:#FACC15"></i>bozza in revisione</span><span><i style="background:#F2811D"></i>prossima da scrivere</span><span><i style="background:#6B7690"></i>in programma</span></div>
</div></section>
<div class="wrap">
{''.join(sez)}
</div>
<div style="height:90px"></div>
</main></div>
<script>{JS}</script>
"""
(D / "anteprima.html").write_text(pagina, encoding="utf-8")
print("anteprima.html", len(pagina) // 1024, "KB")


# ------------------------------------------------------------ pagina navigabile (stessa struttura del blog reale, risorse locali)
extra = css[BASE_LEN:].replace(":root{color-scheme:dark} html{background:#050B18} .reveal{opacity:1!important;transform:none!important}\n", "")
(R / "assets/css/v2-blog-indice.css").write_text("/* ORBIT — indice del blog ad albero (generato da bozze/strumenti/indice.py da bozze/indice/albero.txt) */\n" + extra, encoding="utf-8")

LINK = True
sez_link = costruisci_sez()
shell = (R / "blog/index.html").read_text(encoding="utf-8")
shell = shell.replace('href="../', 'href="../../').replace('src="../', 'src="../../').replace('ORBIT_ASSET_PREFIX = "../"', 'ORBIT_ASSET_PREFIX = "../../"')
shell = re.sub(r"<title>.*?</title>", "<title>Blog ORBIT: tutte le guide (anteprima indice)</title>", shell, flags=re.S)
shell = re.sub(r'<meta name="description"[^>]*>', '<meta name="robots" content="noindex">', shell)
shell = shell.replace('<link rel="stylesheet" href="../../assets/css/v2-blog.css">', '<link rel="stylesheet" href="../../assets/css/v2-blog.css">\n<link rel="stylesheet" href="../../assets/css/v2-blog-indice.css">')
contenuto = f"""<main>
<section class="ind-hero"><div class="wrap">
  <span class="eyebrow">Blog · Indice delle guide</span>
  <h1>Matematica e fisica, <span class="gradient-text">dalla prima superiore all'università</span>.</h1>
  <p>Guide complete e lezioni singole, spiegate con il Metodo ORBIT: prima ragioni tu, poi la regola. Scegli la materia, il livello e l'argomento. Le lezioni con la freccia sono già leggibili.</p>
  <div class="ind-stat"><div><b>{tot_a}</b>guide complete</div><div><b>{tot_l}</b>lezioni</div><div><b>{sum(1 for m in mat for l in m["livelli"] for a in l["argomenti"] for z in a["lezioni"] if (R / "blog" / z["slug"] / "index.html").exists())}</b>già scritte</div></div>
  <div class="ind-tools"><input id="q" type="search" placeholder="Cerca una lezione (es. derivata, discriminante, urti…)" aria-label="Cerca una lezione"><button id="apri" type="button">Apri tutto</button><button id="chiudi" type="button">Chiudi tutto</button></div>
  <div id="esito" aria-live="polite"></div>
  <div class="legenda"><span><i style="background:#34d399"></i>approvata</span><span><i style="background:#FACC15"></i>bozza in revisione</span><span><i style="background:#F2811D"></i>prossima da scrivere</span><span><i style="background:#6B7690"></i>in programma</span></div>
</div></section>
<div class="wrap">
{''.join(sez_link)}
</div>
<div style="height:90px"></div>
</main>"""
shell = re.sub(r"<main>.*?</main>", lambda m: contenuto, shell, flags=re.S)
shell = re.sub(r"<script>/\* orbit-indice-js \*/.*?</script>\s*", "", shell, flags=re.S)
shell = shell.replace("</body>", f"<script>/* orbit-indice-js */{JS}</script>\n</body>")
(D / "index.html").write_text(shell, encoding="utf-8")
print("index.html navigabile", len(shell) // 1024, "KB")


# ------------------------------------------------------------ versione PUBBLICA dell'indice (niente stati interni)
# Regole: compaiono solo materie/livelli/guide che hanno almeno una lezione pubblicata; le altre lezioni di quelle guide
# restano visibili ma spente ("in arrivo"); tutto il resto finisce in un riquadro "Prossimamente". Mai parole come
# "approvato" o "in revisione". Pubblicata = segnata ✓ o già online nell'albero e con la pagina presente.
TUTTE = "--tutte" in sys.argv     # in revisione: considera pubblicate anche le bozze che hanno già la pagina


def pubblicata(z):
    ok = ("fatta", "online", "bozza") if TUTTE else ("fatta", "online")
    return z["stato"] in ok and (R / "blog" / z["slug"] / "index.html").exists()


def costruisci_sez_pubblico(prefisso_post):
    """Mostra TUTTO l'albero. Solo le lezioni già pubblicate sono link; le altre sono visibili, spente, con "in arrivo".
    I livelli con almeno una lezione pubblicata si aprono da soli, gli altri restano chiusi (si aprono con un clic o cercando)."""
    sez = []
    def voce(z):
        t = html.escape(z["t"])
        if pubblicata(z):
            return f'<li class="cliccabile" data-k="{chiave_lezione(z)}"><a href="{prefisso_post}{z["slug"]}/">{t}</a></li>'
        return f'<li class="presto" data-k="{chiave_lezione(z)}">{t}<span class="tag neutro">in arrivo</span></li>'
    for m in mat:
        liv_html = []
        for l in m["livelli"]:
            blocchi = "".join(
                f'<div class="arg" data-k="{chiave_guida(m, l, a)}"><h3>{html.escape(a["nome"])}' +
                "".join(f'<span class="fm">{FORM[f]}</span>' for f in a["formati"] if f in FORM) +
                f'</h3><ul>{"".join(voce(z) for z in a["lezioni"])}</ul></div>' for a in l["argomenti"])
            n_l = sum(len(a["lezioni"]) for a in l["argomenti"]); n_p = sum(1 for a in l["argomenti"] for z in a["lezioni"] if pubblicata(z))
            stato = f"{n_p} disponibili · " if n_p else ""
            nome_l = html.escape(l["nome"])
            liv_html.append(f'<details class="liv"{" open" if n_p else ""}><summary><span>{nome_l}<span class="liv-n">{len(l["argomenti"])} {"guida" if len(l["argomenti"]) == 1 else "guide"} · {stato}{n_l} {"lezione" if n_l == 1 else "lezioni"}</span></span></summary><div class="arg-grid">{blocchi}</div></details>')
        titolo = "Altre materie" if m["nome"] == "Prossimamente" else m["nome"]
        sez.append(f'<section class="mat"><h2>{html.escape(titolo)}</h2>{"".join(liv_html)}</section>')
    return sez, []


def scrivi_pagina_pubblica(out, prefisso_post, prefisso_sito, base_shell):
    sez_p, nascosti = costruisci_sez_pubblico(prefisso_post)
    n_pub = sum(1 for m in mat for l in m["livelli"] for a in l["argomenti"] for z in a["lezioni"] if pubblicata(z))
    shell = base_shell
    if prefisso_sito != "../":      # la pagina non sta in blog/: sposta i percorsi relativi
        shell = shell.replace('href="../', 'href="' + prefisso_sito).replace('src="../', 'src="' + prefisso_sito).replace('ORBIT_ASSET_PREFIX = "../"', f'ORBIT_ASSET_PREFIX = "{prefisso_sito}"')
    shell = re.sub(r"<title>.*?</title>", "<title>Blog di matematica e fisica: guide e lezioni | Orbit Ripetizioni</title>", shell, count=1, flags=re.S)
    shell = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="Guide e lezioni di matematica e fisica spiegate con il Metodo ORBIT: prima ragioni tu, poi la regola. Esempi, grafici interattivi ed esercizi.">', shell, count=1)
    if "v2-blog-indice.css" not in shell:
        shell = shell.replace(f'<link rel="stylesheet" href="{prefisso_sito}assets/css/v2-blog.css">', f'<link rel="stylesheet" href="{prefisso_sito}assets/css/v2-blog.css">\n<link rel="stylesheet" href="{prefisso_sito}assets/css/v2-blog-indice.css">')
        assert "v2-blog-indice.css" in shell
    prossimamente = "".join(f'<span class="chip-presto">{html.escape(x)}</span>' for x in nascosti)
    contenuto = f"""<main>
<section class="ind-hero"><div class="wrap">
  <span class="eyebrow">Blog · Guide e lezioni</span>
  <h1>Matematica e fisica, <span class="gradient-text">spiegate un passo alla volta</span>.</h1>
  <p>Guide complete e lezioni singole con il Metodo ORBIT: prima ragioni tu, poi la regola. Ogni lezione ha esempi svolti, grafici interattivi ed esercizi con aiuti a scalini. Le lezioni già pronte sono cliccabili; le altre arrivano a ondate.</p>
  <div class="ind-stat"><div><b>{n_pub}</b>lezioni disponibili</div><div><b>{tot_l - n_pub}</b>in arrivo</div><div><b>{tot_a}</b>guide</div></div>
  <div class="ind-tools"><input id="q" type="search" placeholder="Cerca una lezione (es. discriminante, derivata…)" aria-label="Cerca una lezione"><button id="apri" type="button">Apri tutto</button><button id="chiudi" type="button">Chiudi tutto</button></div>
  <div id="esito" aria-live="polite"></div>
</div></section>
<div class="wrap">
{''.join(sez_p)}
</div>
<div style="height:90px"></div>
</main>"""
    shell = re.sub(r"<main>.*?</main>", lambda m: contenuto, shell, count=1, flags=re.S)
    shell = re.sub(r"<script>/\* orbit-indice-js \*/.*?</script>\s*", "", shell, flags=re.S)     # toglie la versione precedente dello script
    shell = shell.replace("</body>", f"<script>/* orbit-indice-js */{JS}</script>\n</body>")
    out.write_text(shell, encoding="utf-8")
    return n_pub, len(nascosti)


# stile specifico della versione pubblica (aggiunto al css dell'indice)
css_pub = """
.arg li.presto{color:var(--slate)} .arg li.presto::before{background:var(--slate-light)}
.tag.neutro{background:rgba(255,255,255,.06); color:var(--slate); margin-left:8px}
.arg li.cliccabile::before{background:var(--orange)}
section.mat.prossimamente{margin-top:46px} .pross-lede{color:var(--slate); margin:-4px 0 14px}
.pross-chip{display:flex; flex-wrap:wrap; gap:10px} .chip-presto{font-family:var(--mono); font-size:.74rem; letter-spacing:.04em; color:var(--slate); border:1px dashed rgba(255,255,255,.18); border-radius:100px; padding:7px 14px}
"""
_p = R / "assets/css/v2-blog-indice.css"
_t = _p.read_text(encoding="utf-8")
if "chip-presto" not in _t:
    _p.write_text(_t + css_pub, encoding="utf-8")
base = (R / "blog/index.html").read_text(encoding="utf-8")
# anteprima locale (stessa cartella dell'indice interno): link ai post e risorse a due livelli sopra
shell_prev = base.replace('href="../', 'href="../../').replace('src="../', 'src="../../').replace('ORBIT_ASSET_PREFIX = "../"', 'ORBIT_ASSET_PREFIX = "../../"')
n_pub, n_nasc = scrivi_pagina_pubblica(D / "index-pubblico.html", "../../blog/", "../../", base)
print(f"index-pubblico.html: {n_pub} lezioni pubblicabili, {n_nasc} livelli in 'Prossimamente'")
if "--scrivi-blog" in sys.argv:      # solo al momento dell'integrazione approvata
    scrivi_pagina_pubblica(R / "blog" / "index.html", "./", "../", base)
    print("scritto blog/index.html (versione pubblica)")


# ------------------------------------------------------------ Precedente / Successiva in fondo a ogni lezione
# Ordine dell'albero, una catena per materia (si passa da un anno all'altro). Contano solo le lezioni pubblicate.
NAV_RE = re.compile(r"<!-- lez-nav -->.*?<!-- /lez-nav -->\n*", re.S)


def voce_nav(z, classe, etichetta):
    return (f'<a class="{classe}" href="../{z["slug"]}/" rel="{"prev" if classe == "prec" else "next"}">'
            f'<small>{etichetta}</small><span>{html.escape(z["t"])}</span></a>')


def scrivi_precedente_successiva():
    for m in mat:
        catena = [z for l in m["livelli"] for a in l["argomenti"] for z in a["lezioni"] if pubblicata(z)]
        for i, z in enumerate(catena):
            voci = (voce_nav(catena[i - 1], "prec", "← Precedente") if i else "") + \
                   (voce_nav(catena[i + 1], "succ", "Successiva →") if i + 1 < len(catena) else "")
            p = R / "blog" / z["slug"] / "index.html"
            h = NAV_RE.sub("", p.read_text(encoding="utf-8"))
            if voci:
                blocco = f'<!-- lez-nav -->\n<div class="lez-nav" role="navigation" aria-label="Lezione precedente e successiva">{voci}</div>\n<!-- /lez-nav -->\n\n'
                assert '<div class="post-cta' in h, p
                h = h.replace('<div class="post-cta', blocco + '<div class="post-cta', 1)
            p.write_text(h, encoding="utf-8")
        print(f"precedente/successiva: {m['nome']}, {len(catena)} lezioni")


if "--scrivi-blog" in sys.argv:
    scrivi_precedente_successiva()
