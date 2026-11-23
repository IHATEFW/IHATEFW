#!/usr/bin/env python3
"""
Generador de la terminal de mi perfil de GitHub.

Con este script armo los 4 SVG que se ven en mi README:
  - ihatefw-terminal.svg                -> escritorio, animado
  - ihatefw-terminal-static.svg         -> escritorio, sin animaciones
  - ihatefw-terminal-mobile.svg         -> móvil, animado
  - ihatefw-terminal-mobile-static.svg  -> móvil, sin animaciones

Las versiones estáticas las muestra GitHub a quien tiene activado
"reducir movimiento" en su sistema; ahí aparecen todas las preguntas juntas.

Cómo lo uso:
  1. Cambio lo que quiera en QA (preguntas), THEMES (colores) o SIZES (tamaños).
  2. Lo ejecuto desde la raíz del repo:  python3 assets/terminal/generar.py
  3. Reviso que el texto no se corte y hago commit de los SVG.

Si agrego respuestas más largas, probablemente tenga que subir la altura en SIZES.
Para ver un momento concreto de la animación uso PREVIEW_T, por ejemplo
PREVIEW_T=18 adelanta todo 18 segundos (no lo dejo puesto al hacer commit).
"""
import os
import random
import sys
from xml.sax.saxutils import escape

# Por defecto escribo los SVG en la misma carpeta del script.
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

# Cada pregunta: (pregunta, comando que se "teclea", respuesta).
SLOT = 7                       # segundos que dura cada pregunta en pantalla
QA = [
    ("¿Quién eres?", "whoami",
     "Bruno Marín Espinoza, Ingeniero en Ciberseguridad. Llevo unos 7 años metido en el hacking ético "
     "y la seguridad ofensiva."),
    ("¿Dónde practicas?", "ls ~/plataformas",
     "HackTheBox, TryHackMe y DockerLabs. Cada máquina resuelta termina convertida en apuntes."),
    ("¿Por qué escribes writeups?", "cat writeups.md",
     "Porque a mí también me costó empezar. Explico paso a paso las máquinas más sencillas para que "
     "logres tus primeros hackeos."),
    ("¿Y el lado defensivo?", "fortinet --certs",
     "Fortinet NSE 1-3, FCF y FCA, además de auditoría e ISO 27001. Atacar ayuda a entender cómo defender."),
    ("¿Qué estás construyendo?", "docker compose up",
     "Laboratorios en Docker para enseñar a detectar y parchear vulnerabilidades, siempre en entornos aislados."),
    ("¿Cómo te contacto?", "contact --linkedin",
     "Escríbeme por LinkedIn (/in/ihatefw). Si estás empezando en ciberseguridad, encantado de ayudarte."),
]
N = len(QA)
PERIOD = SLOT * N              # un ciclo completo (42 s con 6 preguntas)
# Los escenarios de fondo se reparten el ciclo; cada uno trae su paleta.
SCENES = [("synth", "Synthwave"), ("rain", "Lluvia"), ("ember", "Brasas")]
SCENE_LEN = PERIOD / len(SCENES)

THEMES = {
    "synth": dict(bg="#140a24", panel="#1c1033", panel2="#170c2b", stroke="#3d2763", muted="#b39ad1",
                  text="#f3e9ff", accent="#ff6ad5", bright="#ffd6f4"),
    "rain":  dict(bg="#06161d", panel="#0b2029", panel2="#081b23", stroke="#1d4150", muted="#8fb5c2",
                  text="#e3f6fb", accent="#38d9f5", bright="#c9f6ff"),
    "ember": dict(bg="#1a0c08", panel="#26130d", panel2="#200f0a", stroke="#55291b", muted="#d1a08a",
                  text="#fff0e8", accent="#ff8a4c", bright="#ffd9c2"),
}

# Semilla fija: así las estrellas, gotas y chispas quedan siempre en el mismo lugar
# y los SVG no cambian entre ejecuciones si no toco nada.
rnd = random.Random(1337)
OFF = float(os.environ.get("PREVIEW_T", "0"))  # solo lo uso para previsualizar


def pct(x):
    return f"{x:.4f}%"


def vars_css(t):
    return ";".join(f"--{k}:{v}" for k, v in t.items())


def scenery():
    o = ['<div class="scenery" aria-hidden="true">']
    # Synthwave: un sol a franjas, el suelo de rejilla que avanza y estrellas
    o.append('<div class="world synth"><div class="glow"></div>')
    for _ in range(40):
        o.append(f'<i class="tw" style="left:{rnd.uniform(0,100):.1f}%;top:{rnd.uniform(0,55):.1f}%;'
                 f'--d:{rnd.uniform(2,6):.1f}s;--dl:-{rnd.uniform(0,6):.1f}s;--s:{rnd.uniform(1,2.4):.1f}px"></i>')
    o.append('<div class="sun"></div><div class="floor"><div class="grid"></div></div></div>')
    # Lluvia: gotas en diagonal y una ciudad con ventanas que se prenden y apagan
    o.append('<div class="world rain">')
    for _ in range(70):
        o.append(f'<i class="drop" style="left:{rnd.uniform(-10,105):.1f}%;--d:{rnd.uniform(.7,1.4):.2f}s;'
                 f'--dl:-{rnd.uniform(0,1.4):.2f}s;--h:{rnd.uniform(14,30):.0f}px;--o:{rnd.uniform(.15,.45):.2f}"></i>')
    o.append('<div class="city">')
    x = 0
    while x < 100:
        w = rnd.uniform(4, 8.5)
        h = rnd.uniform(35, 115)
        o.append(f'<b class="bld" style="left:{x:.1f}%;width:{w:.1f}%;height:{h:.0f}px">')
        for _ in range(int(h // 22)):
            o.append(f'<i class="win" style="left:{rnd.uniform(15,70):.0f}%;top:{rnd.uniform(8,85):.0f}%;'
                     f'--d:{rnd.uniform(3,9):.1f}s;--dl:-{rnd.uniform(0,9):.1f}s"></i>')
        o.append('</b>')
        x += w + rnd.uniform(0.3, 1.5)
    o.append('</div><div class="flash"></div></div>')
    # Brasas: chispas que suben y un resplandor abajo
    o.append('<div class="world ember"><div class="heat"></div>')
    for _ in range(55):
        o.append(f'<i class="spark" style="left:{rnd.uniform(0,100):.1f}%;--d:{rnd.uniform(6,13):.1f}s;'
                 f'--dl:-{rnd.uniform(0,13):.1f}s;--s:{rnd.uniform(1.5,4):.1f}px;--x:{rnd.uniform(-60,60):.0f}px"></i>')
    o.append('</div></div>')
    return "".join(o)


def build(W, H, mobile, animated):
    t0 = THEMES["synth"]
    css = f"""
#ihf{{{vars_css(t0)};position:relative;isolation:isolate;overflow:hidden;height:100%;border-radius:14px;
background:var(--bg);color:var(--text);font:15px/1.65 ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,'Liberation Mono',monospace}}
#ihf *{{box-sizing:border-box}}
#ihf .wrap{{position:relative;z-index:1;padding:{'26px 18px 24px' if mobile else '34px 32px 28px'}}}
#ihf .nav{{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:{'26px' if mobile else '34px'};font-size:12px;color:var(--muted)}}
#ihf .brand{{color:var(--accent);font-weight:700;letter-spacing:.06em}}
#ihf .brand span{{color:var(--muted);font-weight:400}}
#ihf .nav-right{{display:flex;gap:12px;align-items:center}}
#ihf .scene-box{{display:grid;border:1px solid var(--stroke);border-radius:999px;padding:3px 11px;background:var(--panel2)}}
#ihf .scene-name{{grid-area:1/1;color:var(--accent);opacity:0}}
#ihf .live{{display:flex;align-items:center;gap:6px}}
#ihf .live i{{width:7px;height:7px;border-radius:50%;background:var(--accent);box-shadow:0 0 8px var(--accent)}}
#ihf .eyebrow{{color:var(--accent);font-size:12px;letter-spacing:.14em;margin-bottom:12px}}
#ihf h1{{font-size:{'34px' if mobile else '56px'};letter-spacing:-.05em;line-height:1.1;margin:0 0 16px;font-weight:700}}
#ihf h1 .name{{background:linear-gradient(90deg,var(--accent),var(--bright));-webkit-background-clip:text;background-clip:text;color:transparent}}
#ihf .cursor{{color:var(--accent)}}
#ihf .lead{{font:{'15px' if mobile else '17px'}/1.75 system-ui,-apple-system,'Segoe UI',Ubuntu,sans-serif;max-width:720px;margin:0 0 {'24px' if mobile else '30px'}}}
#ihf .terminal{{border:1px solid var(--stroke);background:var(--panel);border-radius:14px;overflow:hidden;box-shadow:0 24px 70px #0007,0 0 0 1px #ffffff05 inset}}
#ihf .termbar{{display:flex;align-items:center;gap:12px;background:var(--panel2);border-bottom:1px solid var(--stroke);padding:11px 16px;font-size:12px;color:var(--muted)}}
#ihf .dots{{display:flex;gap:7px}}
#ihf .dots i{{width:10px;height:10px;border-radius:3px;background:var(--stroke)}}
#ihf .dots i:first-child{{background:var(--accent)}}
#ihf .term-title{{flex:1;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
#ihf .tag{{font-size:10px;color:var(--accent);border:1px solid var(--stroke);border-radius:5px;padding:2px 7px}}
#ihf .term-body{{padding:{'18px 16px 16px' if mobile else '20px 24px 18px'}}}
#ihf .dim{{color:var(--muted);font-size:12px;margin-bottom:14px}}
#ihf .output{{display:grid}}
#ihf .qa{{grid-area:1/1;opacity:0}}
#ihf .q{{font:600 15px/1.5 system-ui,-apple-system,'Segoe UI',Ubuntu,sans-serif;color:var(--bright);margin-bottom:8px}}
#ihf .cmd{{color:var(--accent);margin-bottom:6px;white-space:nowrap}}
#ihf .cmd .p{{color:var(--muted)}}
#ihf .typed{{display:inline-block;vertical-align:bottom;white-space:pre}}
#ihf .r{{overflow-wrap:anywhere}}
#ihf .seq{{display:flex;gap:7px;margin-top:18px}}
#ihf .seq span{{position:relative;width:26px;height:3px;border-radius:3px;background:var(--stroke);overflow:hidden}}
#ihf .seq b{{position:absolute;inset:0;background:var(--accent);transform-origin:left;transform:scaleX(0)}}
#ihf .footer{{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-top:{'20px' if mobile else '24px'};padding-top:14px;border-top:1px solid var(--stroke);font-size:12px;color:var(--muted)}}

#ihf .scenery{{position:absolute;inset:0;z-index:0;overflow:hidden;pointer-events:none}}
#ihf .world{{position:absolute;inset:0;opacity:0}}
#ihf .synth .glow{{position:absolute;inset:0;background:radial-gradient(ellipse 70% 45% at 78% 100%,#ff6ad533,transparent 70%),radial-gradient(ellipse 60% 40% at 10% 0%,#7b4dff26,transparent 70%)}}
#ihf .tw{{position:absolute;width:var(--s);height:var(--s);border-radius:50%;background:#ffe6fb;opacity:.5;animation:ihf-tw var(--d) ease-in-out var(--dl) infinite}}
#ihf .sun{{position:absolute;right:{'-46px' if mobile else '5%'};top:{'-34px' if mobile else '64px'};width:{'130px' if mobile else '190px'};aspect-ratio:1;border-radius:50%;
background:linear-gradient(#ffd36e,#ff6ad5 60%,#a43bff);opacity:{'.22' if mobile else '.35'};
-webkit-mask:repeating-linear-gradient(#000 0 9px,transparent 9px 13px);mask:repeating-linear-gradient(#000 0 9px,transparent 9px 13px);animation:ihf-sun 6s ease-in-out infinite alternate}}
#ihf .floor{{position:absolute;left:-30%;right:-30%;bottom:0;height:200px;perspective:220px;overflow:hidden;-webkit-mask:linear-gradient(transparent,#000 70%);mask:linear-gradient(transparent,#000 70%)}}
#ihf .grid{{position:absolute;inset:-100% 0 0;transform:rotateX(62deg);transform-origin:bottom;opacity:.45;
background:linear-gradient(90deg,#ff6ad580 1px,transparent 1px) 0 0/48px 48px,linear-gradient(#ff6ad580 1px,transparent 1px) 0 0/48px 48px;animation:ihf-grid 2.4s linear infinite}}
#ihf .drop{{position:absolute;top:-40px;width:1.4px;height:var(--h);background:linear-gradient(transparent,#bdefff);opacity:var(--o);transform:rotate(12deg);animation:ihf-drop var(--d) linear var(--dl) infinite}}
#ihf .city{{position:absolute;left:0;right:0;bottom:0;height:140px;opacity:.85}}
#ihf .bld{{position:absolute;bottom:0;background:linear-gradient(#0e2a35,#071820);border-top:1px solid #1d4150;opacity:.9}}
#ihf .win{{position:absolute;width:3px;height:4px;background:#ffe9a8;opacity:.15;animation:ihf-win var(--d) steps(1) var(--dl) infinite}}
#ihf .flash{{position:absolute;inset:0;background:#c9f6ff;opacity:0;animation:ihf-flash 9s linear infinite}}
#ihf .heat{{position:absolute;inset:0;background:radial-gradient(ellipse 90% 35% at 50% 105%,#ff5a1f40,transparent 70%),radial-gradient(ellipse 40% 25% at 15% 100%,#ffb34730,transparent 70%);animation:ihf-heat 4s ease-in-out infinite alternate}}
#ihf .spark{{position:absolute;bottom:-10px;width:var(--s);height:var(--s);border-radius:50%;background:#ffb347;box-shadow:0 0 6px #ff7a2f;animation:ihf-spark var(--d) linear var(--dl) infinite}}

@keyframes ihf-tw{{50%{{opacity:.1}}}}
@keyframes ihf-sun{{to{{transform:translateY(-10px)}}}}
@keyframes ihf-grid{{to{{background-position:0 48px,0 48px}}}}
@keyframes ihf-drop{{to{{transform:translate(-{H*0.22:.0f}px,{H+80}px) rotate(12deg)}}}}
@keyframes ihf-win{{0%{{opacity:.15}}40%{{opacity:.75}}75%{{opacity:.3}}}}
@keyframes ihf-flash{{0%,88%,90.5%,92%,100%{{opacity:0}}89%{{opacity:.09}}91%{{opacity:.06}}}}
@keyframes ihf-heat{{to{{opacity:.6}}}}
@keyframes ihf-spark{{0%{{transform:translate(0,0);opacity:0}}10%{{opacity:.9}}70%{{opacity:.5}}100%{{transform:translate(var(--x),-{H+20}px);opacity:0}}}}
"""
    slot = 100 / N
    if animated:
        fade = 1.2
        # Cada pregunta aparece solo durante su turno, con un fundido suave
        css += (f"@keyframes ihf-qa{{0%{{opacity:0;transform:translateY(6px)}}{pct(fade)}{{opacity:1;transform:none}}"
                f"{pct(slot - fade)}{{opacity:1;transform:none}}{pct(slot)},100%{{opacity:0}}}}\n")
        # El comando se escribe letra por letra y después aparece la respuesta
        css += (f"@keyframes ihf-type{{0%,{pct(1.4)}{{clip-path:inset(0 100% 0 0)}}{pct(4.6)},100%{{clip-path:inset(0 0 0 0)}}}}\n"
                f"@keyframes ihf-resp{{0%,{pct(4.8)}{{opacity:0}}{pct(6.4)},100%{{opacity:1}}}}\n"
                f"@keyframes ihf-bar{{0%{{transform:scaleX(0)}}{pct(slot)}{{transform:scaleX(1)}}{pct(slot+.01)},100%{{transform:scaleX(0)}}}}\n"
                "@keyframes ihf-blink{50%{opacity:0}}\n"
                "#ihf .cursor{animation:ihf-blink 1.1s steps(1) infinite}\n"
                "#ihf .live i{animation:ihf-blink 2s steps(1) infinite}\n")
        for i in range(N):
            d = -((PERIOD - i * SLOT) % PERIOD) - OFF
            css += (f"#ihf .qa-{i}{{animation:ihf-qa {PERIOD}s linear {d}s infinite}}"
                    f"#ihf .qa-{i} .typed{{animation:ihf-type {PERIOD}s steps({len(QA[i][1])}) {d}s infinite}}"
                    f"#ihf .qa-{i} .r{{animation:ihf-resp {PERIOD}s linear {d}s infinite}}"
                    f"#ihf .seq .s-{i}{{animation:ihf-bar {PERIOD}s linear {d}s infinite}}\n")
        # Los escenarios se van fundiendo entre sí y la paleta cambia con ellos
        sp = 100 / len(SCENES)
        css += (f"@keyframes ihf-scene{{0%{{opacity:0}}{pct(3)}{{opacity:1}}{pct(sp - 1)}{{opacity:1}}"
                f"{pct(sp + 2)},100%{{opacity:0}}}}\n")
        for k, (sid, _) in enumerate(SCENES):
            d = -((PERIOD - k * SCENE_LEN) % PERIOD) - OFF
            css += f"#ihf .{sid},#ihf .sn-{sid}{{animation:ihf-scene {PERIOD}s linear {d:.2f}s infinite}}\n"
        frames = "".join(f"{pct(k * sp)}{{{vars_css(THEMES[sid])}}}" for k, (sid, _) in enumerate(SCENES))
        css += f"@keyframes ihf-theme{{{frames}100%{{{vars_css(THEMES[SCENES[0][0]])}}}}}\n"
        css += f"#ihf{{animation:ihf-theme {PERIOD}s steps(1,end) -{OFF}s infinite}}\n"
    else:
        css += ("#ihf .qa{opacity:1;grid-area:auto;margin-bottom:16px}#ihf .qa:last-child{margin-bottom:0}"
                "#ihf .output{display:block}#ihf .seq{display:none}"
                "#ihf .synth,#ihf .sn-synth{opacity:1}#ihf .live i{box-shadow:none}\n")
        css += "#ihf *{animation:none!important}\n"

    qa_html = "".join(
        f'<div class="qa qa-{i}"><div class="q">{escape(q)}</div>'
        f'<div class="cmd"><span class="p">ihatefw@parrot:~$ </span><span class="typed">{escape(c)}</span></div>'
        f'<div class="r">{escape(r)}</div></div>'
        for i, (q, c, r) in enumerate(QA))
    seq = "".join(f'<span><b class="s-{i}"></b></span>' for i in range(N))
    scene_names = "".join(f'<span class="scene-name sn-{sid}">{name}</span>' for sid, name in SCENES)
    lead = ("Ingeniero en Ciberseguridad, conocido como <b>IHATEFW</b>. Resuelvo máquinas, documento cómo lo hice "
            "y lo comparto para que empezar en el hacking no sea tan cuesta arriba.")

    html = f"""<div xmlns="http://www.w3.org/1999/xhtml" style="height:100%;margin:0"><style><![CDATA[{css}]]></style>
<div id="ihf">{scenery()}
<div class="wrap">
<nav class="nav"><div class="brand">~/ihatefw <span>: terminal personal</span></div>
<div class="nav-right">{'' if mobile else '<span class="live"><i></i>en línea</span>'}<span class="scene-box">{scene_names}</span></div></nav>
<section><div class="eyebrow">[ CONEXIÓN ESTABLECIDA ]</div>
<h1>Hola, soy <span class="name">Bruno</span><span class="cursor">_</span></h1>
<p class="lead">{lead}</p></section>
<section class="terminal"><div class="termbar"><div class="dots"><i></i><i></i><i></i></div>
<div class="term-title">ihatefw@parrot: ~/sobre-mi</div><span class="tag">PERFIL</span></div>
<div class="term-body"><div class="dim">curiosidad.sh en ejecución…</div>
<div class="output">{qa_html}</div><div class="seq">{seq}</div></div></section>
<footer class="footer"><span>© IHATEFW · Bruno Marín Espinoza</span><span>HackTheBox · TryHackMe · DockerLabs</span></footer>
</div></div></div>"""

    desc = " ".join(f"{q} {r}" for q, _, r in QA)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'role="img" aria-labelledby="title description"><title id="title">Terminal personal de IHATEFW</title>'
            f'<desc id="description">Hola, soy Bruno, Ingeniero en Ciberseguridad conocido como IHATEFW. {escape(desc)}</desc>'
            f'<rect width="100%" height="100%" rx="14" fill="{t0["bg"]}"/>'
            f'<text x="24" y="55" fill="{t0["accent"]}" font-family="monospace" font-size="22">Hola, soy Bruno (IHATEFW)</text>'
            f'<foreignObject x="0" y="0" width="{W}" height="{H}">{html}</foreignObject></svg>')


# Ancho x alto de cada versión. Si el contenido se corta, aquí lo ajusto.
SIZES = {"desk": (960, 700), "desk_static": (960, 1240), "mob": (420, 780), "mob_static": (420, 1500)}
SIZES.update({k: tuple(map(int, v.split("x"))) for k, v in (a.split("=") for a in sys.argv[2:])})
variants = {
    "ihatefw-terminal.svg": ("desk", False, True),
    "ihatefw-terminal-static.svg": ("desk_static", False, False),
    "ihatefw-terminal-mobile.svg": ("mob", True, True),
    "ihatefw-terminal-mobile-static.svg": ("mob_static", True, False),
}
for name, (key, mobile, anim) in variants.items():
    W, H = SIZES[key]
    with open(f"{OUT}/{name}", "w", encoding="utf-8") as f:
        f.write(build(W, H, mobile, anim))
    print("ok", name, W, H)
