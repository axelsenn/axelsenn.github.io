"""Arma toda la web a partir de la lista PROYECTOS.

Cómo se usa:
  1. Cambiá los textos de acá abajo.
  2. Ejecutá:  python armar_web.py
  3. Subí a GitHub los archivos que cambiaron.

No hace falta instalar nada."""
from html import escape
from pathlib import Path
import dibujos
import re
from zlib import crc32

AQUI = Path(__file__).parent

# ---------------------------------------------------------------- TUS DATOS
NOMBRE = "Axel Senn"
TITULO = "Ingeniería de Sonido"
SUBTITULO = "Técnico electromecánico"   # va chico, debajo del título
PRESENTACION = ("Electrónica de audio, acústica, grabación, mezcla, mastering "
                "y postproducción de sonido, y programación en Python.")
# Programas que se ven debajo de la presentación. Cada línea es un tema: audio, acústica, y electrónica y dibujo técnico
PROGRAMAS = ["Pro Tools · Reaper · Nuendo · iZotope RX · Wwise",
             "REW · Smaart · EASE · CadnaA · INSUL · COMSOL",
             "Altium · AutoCAD · Inventor"]
GITHUB = "https://github.com/axelsenn"
LINKEDIN = "https://www.linkedin.com/in/axel-senn"
WEB = "https://axelsenn.github.io"
UNIVERSIDAD = "UNTREF"
MAIL = "axelsenn1@gmail.com"
CV = "cv-axel-senn.pdf"
CV_INGLES = "cv-axel-senn-english.pdf"
CONTACTO = "axel-senn.vcf"   # contacto para agendar, lo arma este programa

SOBRE_MI = ("Busco sumar experiencia en edición, grabación, sonido en vivo, electrónica de audio, "
            "desarrollo de software y acústica de recintos. Siempre dispuesto a aprender cosas nuevas.")
PALETA = "gris"   # tema inicial: "gris" u "oscuro" (el visitante lo cambia con la lunita)

TEMAS = {"acustica": "Acústica", "electronica": "Electrónica", "audio": "Audio para cine y juegos",
         "codigo": "Código", "diseno": "Diseño"}

# ---------------------------------------------------------------- PROYECTOS
# Cada línea es: (archivo, título, temas, resumen corto, dibujo provisorio)
# El orden de la lista es el orden en la página, pero los completos (los que ya tienen su contenido) van siempre primeros.
# Foto: guardala como img/<archivo>.jpg y reemplaza sola al dibujo.
# Contenido: escribilo en contenido/<archivo>.html y aparece en la página del proyecto.
PROYECTOS = [
    ("parametros-acusticos", "Software de parámetros acústicos", "acustica codigo",
     "Programa en Python que calcula T60, EDT, C80 y D50 a partir de la respuesta al impulso de una sala.", dibujos.parametros),
    ("juego-taxi", "Game Audio", "audio",
     "Sonido interactivo en Wwise para un videojuego de taxi, en función de la hora, la zona y el clima.", dibujos.taxi),
    ("mixer", "Mixer de 3 canales", "electronica",
     "Mixer analógico para DJ con EQ isolator de 3 bandas y cruces ajustables.", dibujos.mixer),
    ("antivibratorios", "Medición de antivibratorios", "acustica codigo",
     "Transmisibilidad medida con Arduino y un acelerómetro MEMS.", dibujos.antivibratorio),
    ("corto-foley", "Foley y mezcla de un corto", "audio",
     "Postproducción de sonido para un corto de cine.", dibujos.foley),
    ("compresor-optico", "Compresor óptico", "electronica",
     "Compresor de audio con su curva de transferencia medida.", dibujos.compresor),
    ("silenciador", "Diseño de un silenciador", "acustica diseno",
     "Del espectro del ruido al diseño del silenciador.", dibujos.silenciador),
    ("estudio-mastering", "Estudio de mastering", "diseno acustica",
     "Dibujo técnico de un estudio de mastering.", dibujos.mastering),
    ("efecto-gibbs", "Efecto de Gibbs", "codigo",
     "Programa en Python que cuantifica el sobreimpulso de las series de Fourier en las discontinuidades de una señal.", dibujos.gibbs),
    ("pre-valvular", "Preamplificador phono valvular", "electronica",
     "Preamplificador a válvulas para bandeja giradiscos.", dibujos.valvula),
    ("acustica-salas", "Concert hall", "acustica diseno",
     "Trabajo de acústica sobre una sala de conciertos.", dibujos.concert),
    ("galpon", "Diseño de un galpón", "acustica diseno",
     "Trabajo de diseño acústico de un galpón.", dibujos.galpon),
    ("medicion-parlante", "Medición de un parlante", "electronica acustica",
     "Trabajo práctico de electroacústica.", dibujos.parlante),
    ("estudio-postproduccion", "Estudio de postproducción", "diseno acustica",
     "Diseño de un estudio con sala Dolby Atmos 7.1.4 y sala de ADR y Foley, dentro de un galpón.", dibujos.postpro),
    ("laboratorio", "Trabajos de laboratorio", "electronica",
     "Fuente doble, preamplificadores y otros circuitos.", dibujos.labo),
    ("isopods", "Isopods", "diseno acustica",
     "Protección auditiva de atenuación variable para música en vivo.", dibujos.isopods),
]
# Los que tienen contenido/<archivo>.html pasan adelante; el resto queda en el orden de la lista
PROYECTOS.sort(key=lambda p: not (AQUI / "contenido" / f"{p[0]}.html").exists())


# ================================================================ DE ACÁ PARA ABAJO SE ARMA EL HTML
def imagen(archivo, titulo, dibujo, base=""):
    """Usa la foto si existe; si no, el dibujo provisorio."""
    for ext in ("jpg", "jpeg", "png", "webp"):
        if (AQUI / "img" / f"{archivo}.{ext}").exists():
            return f'<img src="{base}{version(f"img/{archivo}.{ext}")}" alt="{escape(titulo)}" loading="lazy">'
    return f'<svg viewBox="0 0 400 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{dibujo()}</svg>'


def version(archivo):
    """Agrega un número que cambia con el archivo, para que el navegador no use una copia vieja."""
    return f"{archivo}?v={crc32((AQUI / archivo).read_bytes().replace(bytes([13]), b''))}"


def iconos(base=""):
    """El favicon: el iconito de la pestaña. SVG para los navegadores nuevos, .ico para los viejos y PNG para iPhone."""
    return f'''<link rel="icon" href="{base}favicon.ico" sizes="32x32">
  <link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{base}apple-touch-icon.png">'''


def compartir(titulo):
    """Lo que se ve al mandar el link por WhatsApp o LinkedIn: título y foto. La imagen necesita el link completo."""
    return f'''<meta property="og:title" content="{escape(titulo)}">
  <meta property="og:type" content="website">
  <meta property="og:image" content="{WEB}/{version("img/compartir.jpg")}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">'''


def pagina(titulo, cuerpo, base=""):
    # En el inicio el nombre ya está en grande, así que en el menú va solo en las páginas de proyectos
    nombre = f'    <a class="nombre" href="{base}index.html">{NOMBRE}</a>\n' if base else ""
    return f"""<!DOCTYPE html>
<html lang="es" class="{PALETA}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(titulo)}</title>
  <meta name="description" content="Portfolio de {NOMBRE}, {TITULO.lower()}.">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;500;700&display=swap">
  {compartir(titulo)}
  {iconos(base)}
  <link rel="stylesheet" href="{base}{version("estilos.css")}">
  <script src="{base}{version("tema.js")}"></script>
</head>
<body>
  <header>
{nombre}    <nav>
      <a href="{base}index.html#proyectos">Proyectos</a>
      <a href="{base}index.html#sobre-mi">Sobre mí</a>
      <a href="#contacto">Contacto</a>
      <button id="luna" type="button" aria-label="Cambiar entre modo claro y oscuro" title="Modo claro / oscuro">
        <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5Z"/></svg>
      </button>
    </nav>
  </header>
  <main>
{cuerpo}
  </main>
  <footer id="contacto">
    <h2>Contacto</h2>
    <div>
      <p><a href="mailto:{MAIL}">{MAIL}</a></p>
      <p><a href="{GITHUB}">{GITHUB.replace("https://", "")}</a></p>
      <p><a href="{base}tarjeta.html">Tarjeta digital</a></p>
    </div>
  </footer>
  <script src="{base}{version("fondo.js")}"></script>
</body>
</html>
"""


def armar_inicio():
    filtros = '<label><input type="radio" name="tema" id="t-todos" checked>Todos</label>' + "".join(
        f'<label><input type="radio" name="tema" id="t-{k}">{v}</label>' for k, v in TEMAS.items())
    cuadros = "\n".join(f"""      <a class="cuadro {temas}" href="proyectos/{arch}.html">
        <div class="foto">{imagen(arch, tit, dib)}</div>
        <h3>{escape(tit)}</h3>
        <p>{escape(res)}</p>
      </a>""" for arch, tit, temas, res, dib in PROYECTOS)
    return pagina(f"{NOMBRE} | Portfolio", f"""    <section id="inicio">
      <img class="retrato" src="img/axel.webp" alt="Foto de {NOMBRE}" width="640" height="640">
      <div>
        <h1>{NOMBRE}</h1>
        <p class="titulo">{TITULO}</p>
        <p class="subtitulo">{SUBTITULO}</p>
        <p>{PRESENTACION}</p>
        <p class="programas">{"<br>".join(PROGRAMAS)}</p>
        <a class="boton" href="#proyectos">Ver proyectos</a>
      </div>
    </section>

    <section id="proyectos">
      <h2>Proyectos</h2>
      <fieldset class="filtros"><legend>Filtrar por tema</legend>{filtros}</fieldset>
      <div class="grilla">
{cuadros}
      </div>
    </section>

    <section id="sobre-mi">
      <h2>Sobre mí</h2>
      <div>
        <p class="resumen">{SOBRE_MI}</p>
        <div class="botones">
          <a class="boton" href="{CV}">CV español</a>
          <a class="boton borde" href="{CV_INGLES}" hreflang="en" lang="en">English CV</a>
        </div>
      </div>
    </section>""")


def armar_proyecto(i):
    arch, tit, temas, res, dib = PROYECTOS[i]
    sig = PROYECTOS[(i + 1) % len(PROYECTOS)]
    propio = AQUI / "contenido" / f"{arch}.html"
    contenido = propio.read_text(encoding="utf-8") if propio.exists() else (
        '<p class="falta">En construcción</p>')
    return pagina(f"{tit} | {NOMBRE}", f"""    <article class="ficha">
      <div class="foto">{imagen(arch, tit, dib, "../")}</div>
      <div>
        <h1>{escape(tit)}</h1>
        <p class="temas">{", ".join(TEMAS[t] for t in temas.split())}</p>
        <p class="resumen">{escape(res)}</p>
        {contenido}
      </div>
    </article>
    <nav class="seguir">
      <a href="../index.html#proyectos">Todos los proyectos</a>
      <a href="{sig[0]}.html">Siguiente: {escape(sig[1])}</a>
    </nav>""", "../")


# ---------------------------------------------------------------- TARJETA DIGITAL
def onda():
    """Las barritas de la tarjeta: la altura de cada una, de una punta a la otra."""
    mitad = [4, 8, 6, 12, 18, 10, 22, 30, 16, 26, 38, 24, 44, 34, 52]
    alturas = mitad + [60] + mitad[::-1]
    barras = "".join(f'<rect x="{i * 6}" y="{(60 - a) / 2:g}" width="3" height="{a}" rx="1.5"/>' for i, a in enumerate(alturas))
    return f'<svg class="onda" viewBox="0 0 183 60" aria-hidden="true">{barras}</svg>'


def armar_tarjeta():
    """tarjeta.html: adelante tus datos, atrás el QR. Con tarjeta.html#qr se abre directo en el QR."""
    qr = (AQUI / "img" / "qr-tarjeta.svg").read_text(encoding="utf-8").strip()
    qr = re.sub(r"<metadata.*?</metadata>", "", qr, flags=re.S)   # datos extra del archivo, no hacen falta en la página
    corto = lambda link: link.replace("https://", "").replace("www.", "")
    return f"""<!DOCTYPE html>
<html lang="es" class="{PALETA}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{NOMBRE} | Tarjeta</title>
  <meta name="description" content="Tarjeta de {NOMBRE}, {TITULO.lower()}.">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;500;700&display=swap">
  {compartir(NOMBRE + " | Tarjeta")}
  {iconos()}
  <link rel="stylesheet" href="{version("estilos.css")}">
</head>
<body class="pagina-tarjeta">
  <main>
    <div class="tarjeta">
      <div class="cara frente">
        <p class="uni">{UNIVERSIDAD}</p>
        {onda()}
        <div>
          <h1>{NOMBRE}</h1>
          <p class="titulo">{TITULO}</p>
        </div>
        <div class="datos">
          <a href="mailto:{MAIL}">{MAIL}</a>
          <a href="{LINKEDIN}">{corto(LINKEDIN)}</a>
        </div>
      </div>
      <div class="cara dorso" inert>
        <div class="qr" role="img" aria-label="Código QR que abre esta tarjeta">{qr}</div>
        <p><b>{NOMBRE}</b><br>{corto(WEB)}</p>
      </div>
    </div>
    <div class="acciones">
      <a class="boton" id="guardar" href="{CONTACTO}">Guardar contacto</a>
      <a class="boton borde" href="index.html">Ver portfolio</a>
      <button id="girar" type="button">Mostrar QR</button>
    </div>
  </main>
  <script src="{version("tarjeta.js")}"></script>
  <script src="{version("fondo.js")}"></script>
</body>
</html>
"""


def armar_contacto():
    """El archivo que el celular abre para agendarte. Sin teléfono, porque es público."""
    nombre, apellido = NOMBRE.split(" ", 1)
    return "\r\n".join(["BEGIN:VCARD", "VERSION:3.0", f"N:{apellido};{nombre};;;", f"FN:{NOMBRE}",
                        f"TITLE:{TITULO}", f"ORG:{UNIVERSIDAD}", f"EMAIL;TYPE=INTERNET:{MAIL}",
                        f"URL:{WEB}", f"URL:{LINKEDIN}", "END:VCARD", ""])


(AQUI / "tarjeta.html").write_text(armar_tarjeta(), encoding="utf-8")
(AQUI / CONTACTO).write_bytes(armar_contacto().encode("utf-8"))
(AQUI / "proyectos").mkdir(exist_ok=True)
(AQUI / "index.html").write_text(armar_inicio(), encoding="utf-8")
for i, p in enumerate(PROYECTOS):
    (AQUI / "proyectos" / f"{p[0]}.html").write_text(armar_proyecto(i), encoding="utf-8")
print(f"Listo: index.html, tarjeta.html y {len(PROYECTOS)} páginas de proyectos")
