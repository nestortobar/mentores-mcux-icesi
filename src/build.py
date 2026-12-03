import base64, json, os, html, pathlib, re
from urllib.parse import quote
ROOT=pathlib.Path(__file__).resolve().parent.parent
os.chdir(ROOT)  # todas las rutas son relativas a la raíz del repositorio
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
CFG=json.load(open('data/config.json',encoding='utf-8'))
_neg=open('assets/logo-icesi-negativo.svg',encoding='utf-8').read()
_bg='<rect class="cls-1" width="560" height="288"/>'  # fondo azul del archivo; se quita para ponerlo sobre la foto
LOGO_NEG='data:image/svg+xml;base64,'+base64.b64encode(_neg.replace(_bg,'').encode()).decode()
F='node_modules/@fontsource-variable/plus-jakarta-sans/files/plus-jakarta-sans-%s-wght-normal.woff2'
def icon(n,w='regular'):
    s=open(f'node_modules/@phosphor-icons/core/assets/{w}/{n}{"" if w=="regular" else "-"+w}.svg').read()
    return s.replace('<svg ','<svg class="ic" aria-hidden="true" focusable="false" ')
WA=CFG['whatsapp']
PROGRAM=CFG['url_programa']
def wa(msg): return f'https://wa.me/{WA}?text={quote(msg)}'
WA_GEN=wa(CFG['mensaje_whatsapp'])
d=WA[2:]; WA_TXT=f'+{WA[:2]} {d[:3]} {d[3:6]} {d[6:]}'

CLAVES={'nombre':'name','pais':'country','rol':'role','gancho':'hook','cursos':'courses','actualidad':'company','titular_linkedin':'headline','bio':'bio','destacados':'high','linkedin':'li','slug':'slug'}
MENTORS=[{CLAVES[k]:v for k,v in m.items()} for m in json.load(open('data/mentores.json',encoding='utf-8'))]
e=html.escape
MENTORS.sort(key=lambda m:m['slug']==CFG['director'])  # el director va de último (orden estable para el resto)
ISO=CFG['paises']
N=len(MENTORS); NP=len({m['country'] for m in MENTORS})
FLAGS=''.join(f".f-{c.lower()}{{background-image:url(data:image/svg+xml;base64,{b64(f'node_modules/country-flag-icons/3x2/{c}.svg')})}}" for c in ISO.values())
for m in MENTORS: m['cc']=ISO[m['country']].lower()
def flag(m): return f'<i class="flag f-{m["cc"]}" aria-hidden="true"></i>'
for i,m in enumerate(MENTORS):
    p=[w for w in m['name'].split() if w not in('del',)]
    m['ini']={'miguel-angel-rodrigo-juarez':'MR','juan-sebastian-sierra':'SS','marta-sylvia-del-rio':'MR','alexandra-mengoni-leon':'AM'}.get(m['slug'],p[0][0]+p[1][0])
    m['tone']=i%4
    m['photo']=''
    for ext,mime in (('jpg','jpeg'),('jpeg','jpeg'),('png','png'),('webp','webp')):
        f=f"assets/fotos/{m['slug']}.{ext}"
        if os.path.exists(f): m['photo']=f'data:image/{mime};base64,'+b64(f); break

def art(m):
    return f'<span class="art t{m["tone"]}" data-slug="{m["slug"]}"><span class="ini" aria-hidden="true">{m["ini"]}</span></span>'

cards=''.join(f'''<li class="reveal" style="--d:{(i%4)*55}ms"><button class="card" type="button" data-i="{i}" aria-haspopup="dialog">
{art(m)}<span class="body"><span class="country">{flag(m)}{m["country"]}</span><span class="name">{e(m["name"])}</span><span class="role">{e(m["role"])}</span><span class="hook">{e(m["hook"])}</span><span class="more">Ver perfil {icon("arrow-right")}</span></span></button></li>''' for i,m in enumerate(MENTORS))
by={m['slug']:(i,m) for i,m in enumerate(MENTORS)}
cols=CFG['mosaico_portada']
mosaic=''.join('<div class="col">'+''.join(f'<button type="button" class="tile" data-i="{by[s][0]}" aria-label="Ver perfil de {e(by[s][1]["name"])}">{art(by[s][1])}<span class="cap"><b>{e(by[s][1]["name"].replace(" Miguel Ángel",""))}</b>{e(by[s][1]["role"])}</span></button>' for s in c)+'</div>' for c in cols)
places=CFG['organizaciones']
# Franja de marcas: solo aparecen las que tienen archivo en assets/logos/. Mismo área visual para todas.
LOGOS=''; strip=''; strip2=''
for o in places:
    f=pathlib.Path('assets/logos')/f"{o['logo']}.svg"
    if not f.exists(): continue
    _,_,vw,vh=map(float,re.search(r'viewBox="([^"]+)"',f.read_text(encoding='utf-8')).group(1).split())
    ar=vw/vh; alto=min(46,max(20,(3600/ar)**.5))*o.get('escala',1); ancho=alto*ar
    LOGOS+=f".lg-{o['logo']}{{--w:{ancho:.0f};--h:{alto:.0f};background-image:url(data:image/svg+xml;base64,{b64(f)})}}"
    strip+=f'<li><span class="lg lg-{o["logo"]}" role="img" aria-label="{e(o["nombre"])}"></span></li>'
    strip2+=f'<li><span class="lg lg-{o["logo"]}"></span></li>'
fonts=''.join(f"@font-face{{font-family:'PJS';font-weight:200 800;font-display:swap;src:url(data:font/woff2;base64,{b64(F%s)}) format('woff2');unicode-range:{r}}}" for s,r in (('latin','U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122,U+2190-2193'),('latin-ext','U+0100-024F,U+1E00-1EFF')))
WI=icon('whatsapp-logo','fill'); LI=icon('linkedin-logo','fill')
data=[{k:m[k] for k in ('slug','name','country','role','courses','company','headline','bio','high','li','ini','tone','photo','cc')} for m in MENTORS]

CSS=open('src/style.css',encoding='utf-8').read(); JS=open('src/app.js',encoding='utf-8').read()
page=f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Mentores de la Maestría en UX, Universidad Icesi</title>
<meta name="description" content="Conoce a los {N} mentores de la Maestría en Creación de Experiencias Digitales UX de la Universidad Icesi.">
<style>{fonts}:root{{--hero:url(data:image/webp;base64,{b64('assets/hero.webp')})}}{CSS}{FLAGS}{LOGOS}</style></head><body>
<header class="hero">
 <div class="wrap nav"><img class="logo" src="{LOGO_NEG}" alt="Universidad Icesi">
  <a class="btn primary navbtn" href="{PROGRAM}" target="_blank" rel="noopener"><span>Ver el programa</span>{icon("arrow-up-right")}</a></div>
 <div class="wrap hero-grid">
  <div class="intro">
   <h1>Aprende UX con <em>quienes lo hacen</em></h1>
   <p class="lead">{N} mentores de {NP} países diseñaron las clases de la Maestría en Creación de Experiencias Digitales UX. Cada encuentro en vivo es una mentoría.</p>
   <div class="actions"><a class="btn ghost" href="#mentores" data-scroll="mentores"><span>Conocer a los mentores</span></a>
   <a class="btn ghost" href="{WA_GEN}" target="_blank" rel="noopener">{WI}<span>Hablar por WhatsApp</span></a></div>
  </div>
  <div class="mosaic">{mosaic}</div>
 </div>
</header>
<main>
<section class="places" aria-label="Organizaciones en la trayectoria de los mentores">
 <p class="wrap">Su experiencia viene de</p>
 <div class="marquee"><ul>{strip}</ul><ul aria-hidden="true">{strip2}</ul></div>
</section>
<section class="wrap mentors" id="mentores">
 <h2>Conoce a tus mentores</h2>
 <p class="sub">Elige un perfil para ver su trayectoria, sus cursos y su LinkedIn.</p>
 <ul class="grid">{cards}
  <li class="cta-tile reveal"><div><h3>¿Quieres aprender con ellos?</h3><p>El área comercial te cuenta sobre fechas, costos y admisión.</p></div>
  <a class="btn primary" href="{WA_GEN}" target="_blank" rel="noopener">{WI}<span>Hablar por WhatsApp</span></a></li>
 </ul>
</section>
<section class="how"><div class="wrap how-grid">
 <div class="reveal"><h2>Por qué hablamos de mentores</h2>
 <p class="claim">Experiencia de la industria con respaldo académico. Cada curso apunta a lo que sabrás hacer al graduarte.</p></div>
 <ol>
  <li class="reveal"><h3>Diseñan lo que enseñan</h3><p>Cada mentor crea su curso desde su propia experiencia, alineado con los resultados de aprendizaje trazados por la maestría.</p></li>
  <li class="reveal"><h3>Con respaldo pedagógico</h3><p>Expertos en diseño instruccional y pedagogía tutelan ese diseño, para convertir la experiencia profesional en una ruta de aprendizaje.</p></li>
  <li class="reveal"><h3>Competencias que son un compromiso</h3><p>Detrás de cada curso están las competencias con las que nos comprometemos con nuestros graduados.</p></li>
  <li class="reveal" style="--d:60ms"><h3>Te acompañan en vivo</h3><p>Cada sesión sincrónica es una oportunidad para llevar tus preguntas y recibir mentoría.</p></li>
 </ol>
</div></section>
<section class="close"><div class="wrap close-in">
 <h2 class="reveal">Tu próxima mentoría empieza con una conversación</h2>
 <div class="actions"><a class="btn primary" href="{WA_GEN}" target="_blank" rel="noopener">{WI}<span>Hablar por WhatsApp</span></a>
 <a class="btn ghost" href="{PROGRAM}" target="_blank" rel="noopener"><span>Ver el programa</span>{icon("arrow-up-right")}</a></div>
</div></section>
</main>
<footer><div class="wrap foot"><img class="logo" src="{LOGO_NEG}" alt="Universidad Icesi"><p>Cali, Colombia. SNIES 116133.<br>WhatsApp {WA_TXT}</p></div></footer>
<a class="fab" href="{WA_GEN}" target="_blank" rel="noopener">{WI}<span>Hablar por WhatsApp</span></a>
<dialog id="dlg" aria-labelledby="d-name">
 <div class="sheet">
  <button type="button" class="round close-x" id="d-close" aria-label="Cerrar perfil">{icon("x")}</button>
  <div class="pane" id="pane">
   <aside><span class="art" id="d-art"></span><div class="who"><span class="country" id="d-country"></span><h2 id="d-name" tabindex="-1"></h2><p id="d-role"></p></div></aside>
   <div class="info" id="info">
    <h3>Cursos que mentorea</h3><ul class="chips" id="d-courses"></ul>
    <p class="bio" id="d-bio"></p>
    <h3>Para destacar</h3><ul class="high" id="d-high"></ul>
    <h3>Hoy</h3><p id="d-company"></p><p class="headline" id="d-headline"></p>
    <div class="links"><a class="btn line" id="d-li" target="_blank" rel="noopener">{LI}<span>Ver LinkedIn</span></a></div>
   </div>
  </div>
  <div class="pager"><button type="button" class="step" id="d-prev">{icon("arrow-left")}<span id="d-pn"></span></button>
   <span class="count" aria-live="polite"><span id="d-count"></span><span class="keys">Usa las flechas del teclado</span></span>
   <button type="button" class="step next" id="d-next"><span id="d-nn"></span>{icon("arrow-right")}</button></div>
 </div>
</dialog>
<script>const MENTORS={json.dumps(data,ensure_ascii=False)};
{JS}</script></body></html>'''
pathlib.Path('docs').mkdir(exist_ok=True)
open('docs/index.html','w',encoding='utf-8').write(page)
print(len(page)//1024,'KB;',sum(bool(m['photo']) for m in MENTORS),'fotos')
