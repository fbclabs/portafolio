"""Genera el portafolio multipágina (HTML estático) a partir de los datos de abajo.

Uso: python build.py  → escribe index.html, proyectos.html, proyectos/*.html, sobre-mi.html, contacto.html
"""
from html import escape
from pathlib import Path

RAIZ = Path(__file__).parent
EMAIL = "fernando.chicas777@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/fernando-chicas-90a297237"
GITHUB = "https://github.com/fbclabs"

PROYECTOS = [
    dict(ot="OT-09", slug="milpa-viva", titulo="Milpa Viva", fecha="Noviembre 2026",
         evento="Hackathon AI in Action, CUBO AI", img="milpa", sello=None,
         repo="https://github.com/CUBO-IA/milpa-viva-Nemotron-Felicito-Fernando",
         resumen="Agricultores sintéticos prueban alertas climáticas y programas agrícolas antes de llegar al campo.",
         problema="Una alerta climática o un programa de apoyo puede ser técnicamente correcto y aun así no entenderse en el campo. Probarlo con productores reales es lento y caro.",
         solucion="Milpa Viva crea un panel de agricultores sintéticos a partir de Nemotron Personas El Salvador y compara dos versiones de un mismo mensaje. Mide adopción, intención y barreras por departamento, y muestra el detalle de cada agricultor.",
         stack=["Python", "Nemotron Personas El Salvador", "Inferencia local", "Streamlit", "Plotly"],
         galeria=[("milpa-lg", "Dashboard con avance de las corridas, tabla por departamento y mapa de adopción")]),
    dict(ot="OT-08", slug="leyendas-sv", titulo="Leyendas SV: El Último Rezo", fecha="Noviembre 2026",
         evento="The Game Studio Hackathon, CUBO AI", img="leyendas", sello="Ganador",
         repo="https://github.com/CUBO-IA/Leyendas_SV_El_Ultimo_Rezo_Fernando_Felicito",
         resumen="Juego de investigación con testigos de IA con voz y multijugador en red local.",
         problema="El reto pedía un juego con IA gratuita o local y con personajes de Nemotron Personas El Salvador.",
         solucion="San Jacinto de las Ánimas, la víspera del Día de los Difuntos: nueve vecinos desaparecidos y una noche para resolverlo. El jugador interroga testigos controlados por IA, les presenta evidencias y acusa a una de seis leyendas salvadoreñas. Las reglas son deterministas y el modelo solo redacta, así los testigos no inventan.",
         stack=["Godot 4.7", "FastAPI", "Nemotron", "Voz TTS y STT", "WebSocket"],
         galeria=[("leyendas-interrogatorio", "Interrogatorio a Doña Chonita, vendedora de pupusas"),
                  ("leyendas-lg", "Dos jugadores en la misma partida, cada uno ve a los demás en el pueblo")]),
    dict(ot="OT-07", slug="sketchnet", titulo="SketchNet", fecha="Noviembre 2026",
         evento="Reto MCP, Skills & Agents", img="sketchnet", sello=None,
         repo="https://github.com/fbclabs/sketchnet",
         resumen="Una red dibujada a mano se convierte en una red funcionando en GNS3.",
         problema="Montar una red de práctica en GNS3 es lento: arrastrar equipos, conectar cables y escribir cada IP. El estudiante ya la tiene dibujada en el cuaderno.",
         solucion="Muestras el dibujo a la webcam y escribes /sketchnet. Un subagente lee la topología, tú confirmas, otro la construye en GNS3 con IPs y un tercero la verifica con ping entre todos los equipos.",
         stack=["Claude Code", "Skills y subagentes", "API de GNS3", "Python", "Webcam"],
         galeria=[("sketchnet-lg", "Del dibujo capturado por la webcam a la red construida en GNS3, 12 de 12 pares verificados")]),
    dict(ot="OT-06", slug="coti-ai", titulo="Coti-AI", fecha="Octubre 2026",
         evento="CUBO_AI Challenge, Builders over Prompt Crafters", img="coti", sello=None,
         repo="https://github.com/CUBO-IA/coti-ai",
         resumen="Estimaciones, análisis financiero y ofertas formales de telecom en minutos.",
         problema="Una oferta de telecomunicaciones (site survey, metros de cable, accesorios, personal) puede tardar días en armarse.",
         solucion="Una plataforma web y un bot de Telegram con un agente que cotiza cualquier servicio usando preciarios y ofertas pasadas. La IA interpreta y redacta, Python calcula, y cada precio lleva su fuente. Incluye tablero para gerencia, flujo de aprobación y documentos en Excel, PDF y KMZ.",
         stack=["FastAPI", "HTMX", "SQLite", "RAG con Chroma", "DeepSeek y Gemini", "Telegram"],
         galeria=[("coti-lg", "Tablero de decisiones del gerente"),
                  ("coti-financiero", "Análisis financiero de una oferta con flujo de caja y sensibilidad"),
                  ("coti-login", "Inicio de sesión por rol")]),
    dict(ot="OT-05", slug="pupusasclaw", titulo="PupusasClaw", fecha="Octubre 2026",
         evento="Agent Challenge OpenClaw, CUBO AI", img="pupusas", sello=None,
         repo="https://github.com/CUBO-IA/pupusasClaw",
         resumen="Encargos de pupusas por Telegram con agentes y control de stock.",
         problema="Una pupusería recibe encargos por chat y lleva el inventario a mano.",
         solucion="El cliente encarga por Telegram. Un agente OpenClaw delega en el subagente que toma pedidos, que crea el encargo en la API y descuenta el stock en una sola transacción. La dueña sigue todo en un dashboard en vivo.",
         stack=["OpenClaw", "Telegram", "FastAPI", "SQLite", "HTML y JavaScript"],
         galeria=[("pupusas-lg", "El cliente encarga por Telegram y el dashboard lo muestra al instante"),
                  ("pupusas-encargos", "Lista de encargos con su estado"),
                  ("pupusas-resumen", "Resumen del día con stock bajo y unidades apartadas")]),
    dict(ot="OT-04", slug="help-isp-agent", titulo="HELP! Soporte para ISP de fibra", fecha="Octubre 2026",
         evento="Hackathon BoxLang + AI, Ortus Solutions y ANIA", img="help", sello="2.º lugar",
         repo="https://github.com/fbclabs/help-isp-agent",
         resumen="Agente de soporte FTTH por terminal y Telegram, con aprobación humana.",
         problema="El soporte de un ISP de fibra repite el mismo diagnóstico: identificar al cliente, revisar facturación, incidentes y la ONT.",
         solucion="El agente verifica al cliente, consulta facturación, incidentes del PON y estado de la ONT, contrasta con un catálogo de 18 fallas y abre tickets. Las acciones de riesgo se aprueban en código: el cliente autoriza el reinicio y el operador del NOC aprueba las visitas.",
         stack=["BoxLang", "BoxLang AI", "DeepSeek", "Telegram", "JSON"],
         galeria=[("help-lg", "Cliente en Telegram y operador aprobando la visita en la consola")]),
    dict(ot="OT-03", slug="sitio-workshop", titulo="Sitio del workshop", fecha="Octubre 2026",
         evento="Cross-App Agent Lab, CUBO AI", img="workshop", sello=None,
         repo="https://github.com/fbclabs/cubo-ai-workshop-website",
         resumen="Requisitos, alcance e issues del sitio del workshop.",
         problema="El workshop necesitaba un sitio para anunciarse y registrar participantes.",
         solucion="Organicé el trabajo técnico desde el documento de requisitos: alcance del MVP, requisitos funcionales y no funcionales, e issues de planificación en GitHub.",
         stack=["GitHub Issues", "HTML", "CSS", "JavaScript"],
         galeria=[("workshop-lg", "README con el alcance y los requisitos del MVP")]),
    dict(ot="OT-02", slug="practica-git", titulo="Práctica de Git", fecha="Septiembre 2026",
         evento="Programa CUBO AI", img="git", sello=None,
         repo="https://github.com/fbclabs/Practica-git",
         resumen="Commits, push y resolución de conflictos de merge.",
         problema="Practicar el flujo de trabajo con Git y GitHub.",
         solucion="Una serie de commits con cambios, eliminación de archivos y un conflicto de merge resuelto.",
         stack=["Git", "GitHub", "HTML"],
         galeria=[("git-lg", "Historial de commits y archivo index.html")]),
    dict(ot="OT-01", slug="workshop-python", titulo="Workshop de Python", fecha="Agosto 2026",
         evento="Programa CUBO AI", img="python", sello=None,
         repo="https://github.com/fbclabs/workshop-python",
         resumen="Login por consola con validación de usuario y contraseña.",
         problema="Primer ejercicio del programa: variables, entrada de datos y ciclos.",
         solucion="Un login que pide usuario y contraseña hasta que coinciden.",
         stack=["Python"],
         galeria=[("python-lg", "Código y ejecución en la terminal")]),
]

NAV = [("Inicio", "/"), ("Proyectos", "/proyectos"), ("Sobre mí", "/sobre-mi"), ("Contacto", "/contacto")]


def page(titulo, activo, cuerpo, desc="Profesional en telecomunicaciones con más de 11 años de experiencia. Proyectos de IA construidos en CUBO AI 2026."):
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if nombre == activo else ""}>{nombre}</a>' for nombre, href in NAV)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(titulo)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(titulo)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="https://fernando-chicas-portafolio.vercel.app/assets/img/og.jpg">
<meta property="og:type" content="website">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/belleza-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/ysabeau-office-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/styles.css">
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="top"><div class="wrap top-in">
  <a class="mark" href="/" aria-label="fbc-labs, inicio"><img src="/assets/img/fbc-labs.svg" alt="" width="575" height="107"></a>
  <nav aria-label="Secciones">{nav}<a class="ext" href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></nav>
</div></header>
<main id="contenido">
{cuerpo}
</main>
<footer class="fine"><div class="wrap fine-in"><span>© 2026 Fernando Chicas</span><span>Asesor de tecnología y redes, San Salvador</span></div></footer>
</body>
</html>
"""


def sello(p):
    return f'<span class="stamp">{escape(p["sello"])}</span>' if p["sello"] else ""


def inicio():
    destacados = [p for p in PROYECTOS if p["slug"] in ("leyendas-sv", "coti-ai", "sketchnet")]
    tarjetas = "".join(f"""
      <a class="mini" href="/proyectos/{p['slug']}">
        <img src="/assets/img/{p['img']}.webp" alt="" loading="lazy">
        <span class="mini-txt"><b>{p['ot']}</b><strong>{escape(p['titulo'].split(':')[0])}</strong></span>
      </a>""" for p in destacados)
    cuerpo = f"""
<div class="home">
<section class="hero"><div class="wrap hero-in">
  <div class="name">
    <h1>Fernando<br>Chicas<span class="o" aria-hidden="true">.</span></h1>
    <div class="sub">
      <p>Profesional en telecomunicaciones con más de 11 años en redes móviles, fibra óptica e infraestructura IP. Hoy también construyo agentes de IA que hacen el trabajo pesado.</p>
      <p class="meta"><b>Asesor de tecnología y redes</b><br>San Salvador, El Salvador</p>
    </div>
    <div class="actions"><a class="btn" href="/proyectos">Ver órdenes de trabajo</a><a class="btn ghost-dark" href="/contacto">Contactarme</a></div>
  </div>
  <div class="pic"><img src="/assets/img/fernando.webp" alt="Retrato de Fernando Chicas" width="900" height="1205" fetchpriority="high"><div class="tape" aria-hidden="true"></div></div>
</div></section>
<section class="cubo"><div class="wrap cubo-in">
  <p><b>Hecho en CUBO AI.</b> Todos los proyectos de este portafolio los construí durante el programa de especialización en inteligencia artificial de CUBO AI, en 2026.</p>
  <a href="/proyectos">Ver los 9 proyectos</a>
</div></section>
<section class="band"><div class="wrap band-in">
  <ul class="ticker" aria-label="En números">
    <li><strong>11+ años</strong>en telecomunicaciones</li>
    <li><strong>9 proyectos</strong>de IA en 2026</li>
    <li><strong>1.º lugar</strong>The Game Studio</li>
    <li><strong>2.º lugar</strong>BoxLang + AI</li>
  </ul>
  <div class="minis" aria-label="Proyectos destacados">{tarjetas}</div>
</div></section>
</div>"""
    return page("Fernando Chicas · Asesor de tecnología y redes", "Inicio", cuerpo)


def proyectos():
    tarjetas = "".join(f"""
    <a class="card" href="/proyectos/{p['slug']}">
      <img src="/assets/img/{p['img']}.webp" alt="" loading="lazy">
      <span class="card-body">
        <span class="top-line"><b>{p['ot']}</b><span>{p['fecha']}</span></span>
        <strong class="card-t">{escape(p['titulo'])}</strong>
        <span class="ev">{escape(p['evento'])}</span>
        <span class="card-p">{escape(p['resumen'])}</span>
        {sello(p)}
      </span>
    </a>""" for p in PROYECTOS)
    cuerpo = f"""
<section class="section"><div class="wrap">
  <div class="sec-head"><div><h2>Órdenes de trabajo</h2><p class="cubo-tag"><b>Hechos en CUBO AI</b>, programa de especialización en IA 2026</p></div><p>Nueve proyectos, del más reciente al primero. Cada uno es un problema real, una demo funcionando y el código en GitHub. Abre una orden para ver el detalle.</p></div>
  <div class="cards">{tarjetas}
  </div>
</div></section>"""
    return page("Proyectos · Fernando Chicas", "Proyectos", cuerpo)


def detalle(i, p):
    ant = PROYECTOS[i + 1] if i + 1 < len(PROYECTOS) else None   # más antiguo
    sig = PROYECTOS[i - 1] if i > 0 else None                     # más reciente
    galeria = "".join(
        f'<figure><img src="/assets/img/{img}.webp" alt="{escape(alt)}" loading="{"eager" if n == 0 else "lazy"}"><figcaption>{escape(alt)}</figcaption></figure>'
        for n, (img, alt) in enumerate(p["galeria"]))
    stack = "".join(f"<li>{escape(s)}</li>" for s in p["stack"])
    pie = (f'<a class="pn prev" href="/proyectos/{ant["slug"]}"><span>Orden anterior</span><strong><em>{ant["ot"]}</em> {escape(ant["titulo"])}</strong></a>' if ant else "<span></span>") + \
          (f'<a class="pn next" href="/proyectos/{sig["slug"]}"><span>Orden siguiente</span><strong><em>{sig["ot"]}</em> {escape(sig["titulo"])}</strong></a>' if sig else "<span></span>")
    cuerpo = f"""
<section class="section detail"><div class="wrap">
  <a class="back" href="/proyectos">Todas las órdenes</a>
  <div class="d-grid">
    <aside class="d-info">
      <div class="top-line"><b>{p['ot']}</b><span>{p['fecha']}</span></div>
      <h1 class="d-t">{escape(p['titulo'])}</h1>
      <p class="ev">{escape(p['evento'])}</p>
      {sello(p)}
      <h2 class="d-h">El problema</h2><p>{escape(p['problema'])}</p>
      <h2 class="d-h">Lo que construí</h2><p>{escape(p['solucion'])}</p>
      <h2 class="d-h">Tecnologías</h2><ul class="stack">{stack}</ul>
      <a class="btn" href="{p['repo']}" target="_blank" rel="noopener">Ver repositorio en GitHub</a>
    </aside>
    <div class="gallery">{galeria}</div>
  </div>
  <nav class="prevnext" aria-label="Otras órdenes">{pie}</nav>
</div></section>"""
    return page(f"{p['titulo']} · Fernando Chicas", "Proyectos", cuerpo, desc=p["resumen"])


def sobre_mi():
    cuerpo = f"""
<section class="section"><div class="wrap about">
  <div class="about-pic"><img src="/assets/img/fernando.webp" alt="Retrato de Fernando Chicas" loading="lazy"></div>
  <div>
    <h2>Sobre mí</h2>
    <p class="lead">Soy profesional en telecomunicaciones con más de 11 años de experiencia y asesor de tecnología y redes. Acompaño a las empresas en la planificación, selección e implementación de soluciones de conectividad e infraestructura, e integro inteligencia artificial para optimizar sus procesos.</p>
    <ul class="facts">
      <li><b>Redes móviles.</b> Seis años liderando proyectos GSM, WCDMA y LTE a nivel nacional para los cuatro operadores móviles del país.</li>
      <li><b>Fibra e infraestructura.</b> Diseño y operación de redes GPON/FTTx, LAN/WAN y RF con equipos Huawei, Nokia, Cisco y MikroTik.</li>
      <li><b>Liderazgo.</b> Coordino equipos multidisciplinarios y convierto el alcance técnico en planes de trabajo claros, con seguimiento desde el arranque hasta el cierre del proyecto.</li>
      <li><b>Gestión.</b> Propuestas técnicas, presupuestos y tableros ejecutivos para la alta dirección.</li>
      <li><b>IA aplicada.</b> Python, Git/GitHub, APIs de LLM, RAG y n8n para agentes que cotizan, diagnostican y automatizan.</li>
      <li><b>Formación continua.</b> Insignias verificables en redes, seguridad, infraestructura en la nube e inteligencia artificial: <a href="https://www.credly.com/users/eliheser-fernando-beltraan-chicas" target="_blank" rel="noopener" aria-label="Insignias de Google Cloud en Credly">Google Cloud</a> · <a href="https://www.credly.com/users/fernando-chicas" target="_blank" rel="noopener" aria-label="Insignias de Cisco e IBM en Credly">Cisco e IBM</a></li>
    </ul>
  </div>
</div></section>"""
    return page("Sobre mí · Fernando Chicas", "Sobre mí", cuerpo)


def contacto():
    cuerpo = f"""
<section class="section contact"><div class="wrap contact-in">
  <h2>¿Tienes una<br>orden nueva?</h2>
  <div class="contact-side">
    <p>Si tienes una red, un proceso lento o una idea que necesita un agente de IA, escríbeme.</p>
    <a class="c-row" href="mailto:{EMAIL}"><span>Correo</span><strong>{EMAIL}</strong></a>
    <a class="c-row" href="{LINKEDIN}" target="_blank" rel="noopener"><span>LinkedIn</span><strong>fernando-chicas</strong></a>
    <a class="c-row" href="{GITHUB}" target="_blank" rel="noopener"><span>GitHub</span><strong>fbclabs</strong></a>
  </div>
</div></section>"""
    return page("Contacto · Fernando Chicas", "Contacto", cuerpo)


def main():
    (RAIZ / "index.html").write_text(inicio(), encoding="utf-8")
    (RAIZ / "sobre-mi.html").write_text(sobre_mi(), encoding="utf-8")
    (RAIZ / "contacto.html").write_text(contacto(), encoding="utf-8")
    (RAIZ / "proyectos").mkdir(exist_ok=True)
    (RAIZ / "proyectos" / "index.html").write_text(proyectos(), encoding="utf-8")
    for i, p in enumerate(PROYECTOS):
        (RAIZ / "proyectos" / f"{p['slug']}.html").write_text(detalle(i, p), encoding="utf-8")
    print("ok:", 4 + len(PROYECTOS), "páginas")


if __name__ == "__main__":
    main()
