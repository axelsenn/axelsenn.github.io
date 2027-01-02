"""Dibujos provisorios de cada proyecto, hechos con Python.
Se usan solo hasta que haya una foto en img/ con el nombre del proyecto.
Cada función devuelve un dibujo SVG de 400 x 400."""
import math

# Los colores salen de estilos.css, así cambian junto con el resto de la página
P, C, A, T, W = "var(--azul)", "var(--acero)", "var(--claro)", "var(--tinta)", "var(--blanco)"
D = "var(--acento)"   # el color que destaca: uno o dos detalles por dibujo


def rect(x, y, w, h, c, r=0):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{c}" rx="{r}"/>'

def circ(x, y, r, c):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{c}"/>'

def poli(puntos, c):
    return f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in puntos)}" fill="{c}"/>'

def linea(puntos, c, g=8):
    return (f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in puntos)}" fill="none" '
            f'stroke="{c}" stroke-width="{g}" stroke-linejoin="round" stroke-linecap="round"/>')

def curva(f, c, g=8, n=160):
    """Dibuja y = f(t), con t de 0 a 1 a lo ancho del cuadrado."""
    return linea([(400 * i / n, f(i / n)) for i in range(n + 1)], c, g)

def perilla(x, y, r, ang, c=W, marca=T):
    a = math.radians(ang)
    return circ(x + 5, y + 7, r, "#0003") + circ(x, y, r, c) + linea(
        [(x + r * .35 * math.sin(a), y - r * .35 * math.cos(a)), (x + r * .8 * math.sin(a), y - r * .8 * math.cos(a))], marca, 7)


def parametros():      # respuesta al impulso que decae
    s = rect(0, 0, 400, 400, P)
    for i in range(19):
        h = 270 * math.exp(-i / 6) * (1 if i % 3 else .72)
        s += rect(28 + i * 18.5, 330 - h, 11, h, D if i == 0 else C if i < 5 else W)
    return s + rect(0, 330, 400, 5, W)

def mastering():       # planta de una sala con dos monitores y el punto de escucha
    s = rect(0, 0, 400, 400, A) + poli([(90, 60), (310, 60), (350, 190), (350, 345), (50, 345), (50, 190)], W)
    s += linea([(90, 60), (310, 60), (350, 190), (350, 345), (50, 345), (50, 190), (90, 60)], T, 10)
    s += linea([(130, 122), (200, 246), (270, 122), (130, 122)], C, 4)
    s += f'<g transform="rotate(-30 130 118)">{rect(108, 98, 44, 36, P)}</g><g transform="rotate(30 270 118)">{rect(248, 98, 44, 36, P)}</g>'
    return s + rect(130, 178, 140, 30, T) + circ(200, 250, 20, D)

def postpro():         # sala con pantalla, consola y butacas
    s = rect(0, 0, 400, 400, T) + poli([(0, 400), (90, 235), (310, 235), (400, 400)], P)
    s += rect(80, 70, 240, 135, W) + poli([(80, 205), (190, 110), (250, 165), (285, 135), (320, 170), (320, 205)], C) + circ(270, 105, 16, D)
    s += poli([(95, 330), (120, 280), (280, 280), (305, 330)], A)
    return s + "".join(rect(130 + i * 24, 290 + (i * 7) % 16, 9, 14, T) for i in range(6))

def foley():           # claqueta
    s = rect(0, 0, 400, 400, C) + rect(70, 165, 260, 175, T, 6)
    barra = rect(70, 118, 260, 40, W) + "".join(poli([(80 + i * 66, 118), (112 + i * 66, 118), (96 + i * 66, 158), (64 + i * 66, 158)], T) for i in range(4))
    s += f'<g transform="rotate(-13 70 158)">{barra}</g>'
    return s + linea([(95 + i * 7, 252 + 45 * math.sin(i * 1.9) * math.sin(math.pi * i / 30)) for i in range(31)], D, 6)

def taxi():            # taxi de noche en la ciudad
    s = rect(0, 0, 400, 400, P) + circ(320, 80, 34, W)
    for x, y, w in [(0, 130, 75), (85, 90, 70), (165, 150, 85), (262, 115, 60), (332, 160, 68)]:
        s += rect(x, y, w, 200, T) + "".join(rect(x + 12 + 22 * i, y + 18 + 30 * j, 9, 13, A) for i in range(int(w // 25)) for j in range(3) if (i + j) % 2 == 0)
    s += rect(0, 318, 400, 82, "#0b0e12") + "".join(rect(20 + i * 100, 368, 55, 7, W) for i in range(4))
    s += poli([(118, 262), (150, 208), (258, 208), (296, 262)], A) + rect(66, 258, 276, 62, A, 14)
    s += poli([(136, 260), (159, 220), (199, 220), (199, 260)], W) + poli([(211, 260), (211, 220), (252, 220), (276, 260)], W)
    s += "".join(rect(76 + i * 22, 284 + 9 * (i % 2), 22, 9, T) for i in range(11)) + rect(180, 190, 52, 18, D, 3)
    return s + "".join(circ(x, 322, 28, T) + circ(x, 322, 12, W) for x in (130, 280))

def gibbs():           # onda cuadrada sumando 1, 3 y 15 armónicos
    def serie(n):
        return lambda t: 200 - 125 * 4 / math.pi * sum(math.sin(2 * math.pi * (2 * k + 1) * 1.5 * t) / (2 * k + 1) for k in range(n))
    return rect(0, 0, 400, 400, P) + curva(serie(1), A, 9) + curva(serie(3), D, 7) + curva(serie(15), W, 6, 500)

def antivibratorio():  # máquina apoyada sobre resortes
    s = rect(0, 0, 400, 400, A) + rect(0, 330, 400, 70, T) + rect(80, 100, 240, 115, P, 8)
    s += circ(160, 157, 34, W) + circ(160, 157, 12, P) + rect(228, 134, 62, 46, D, 4) + rect(238, 146, 42, 6, W) + rect(238, 160, 28, 6, W)
    for x in (125, 275):
        s += linea([(x, 215)] + [(x + (26 if i % 2 else -26), 228 + i * 13) for i in range(8)] + [(x, 330)], T, 8)
    return s

def labo():            # pantalla de osciloscopio
    s = rect(0, 0, 400, 400, C) + rect(50, 60, 300, 210, T, 14)
    s += "".join(rect(50 + i * 50, 60, 2, 210, "#fff3") for i in range(1, 6)) + "".join(rect(50, 60 + i * 42, 300, 2, "#fff3") for i in range(1, 5))
    s += linea([(62 + i * 2.76, 165 - 62 * math.sin(i * .16)) for i in range(101)], D, 8)
    return s + perilla(100, 325, 27, -40) + perilla(180, 325, 27, 20) + circ(268, 325, 15, T) + circ(322, 325, 15, P)

def concert():         # sala de conciertos vista desde arriba
    s = rect(0, 0, 400, 400, C) + poli([(120, 50), (280, 50), (375, 360), (25, 360)], T) + poli([(133, 64), (267, 64), (283, 118), (117, 118)], D)
    for j in range(7):
        r, n = 90 + j * 31, 7 + j * 2
        s += "".join(circ(200 + r * math.sin(a), 62 + r * math.cos(a), 6.5, W) for a in [(-.42 + .84 * i / (n - 1)) for i in range(n)])
    return s

def galpon():          # galpón en corte, con el sonido rebotando adentro
    s = rect(0, 0, 400, 400, C) + rect(0, 325, 400, 75, P) + poli([(40, 325), (40, 165), (200, 75), (360, 165), (360, 325)], T)
    s += poli([(58, 310), (58, 175), (200, 95), (342, 175), (342, 310)], A)
    s += linea([(105, 270), (200, 95), (295, 270)], D, 6) + linea([(105, 270), (200, 310), (295, 270)], D, 6)
    return s + linea([(105, 270), (295, 270)], W, 6) + circ(105, 270, 17, D) + circ(295, 270, 17, P)

def isopods():         # un isópodo visto de arriba
    s = rect(0, 0, 400, 400, A)
    for lado in (-1, 1):
        s += "".join(linea([(200 + lado * 65, 125 + i * 27), (200 + lado * 122, 118 + i * 31)], T, 7) for i in range(7))
        s += linea([(200 + lado * 25, 78), (200 + lado * 60, 40), (200 + lado * 95, 38)], T, 7)
    for i in range(9):
        w = 92 * math.sqrt(max(.12, 1 - ((i - 3.7) / 5.4) ** 2))
        s += rect(200 - w, 78 + i * 29, 2 * w, 25, D if i == 4 else P if i % 2 else T, 12)
    return s + circ(180, 90, 5, W) + circ(220, 90, 5, W)

def silenciador():     # silenciador en corte: entra ruido y sale atenuado
    s = rect(0, 0, 400, 400, P) + rect(100, 105, 200, 190, W, 10) + rect(0, 165, 400, 70, W)
    s += "".join(rect(118 + i * 58, y, 46, 34, A) for i in range(3) for y in (120, 246))
    def ruido(t):
        amp = 28 if t < .28 else max(4, 28 - (t - .28) * 55)
        return 200 + amp * math.sin(t * 95)
    return s + curva(ruido, D, 6, 300)

def valvula():         # válvula de vacío
    s = rect(0, 0, 400, 400, T) + '<path d="M125,300V140Q125,50 200,50Q275,50 275,140V300Z" fill="#ffffff33"/>' + circ(200, 180, 62, "#ffffff22")
    s += rect(160, 120, 80, 125, P) + rect(172, 132, 56, 101, D) + "".join(rect(164, 146 + i * 15, 72, 4, W) for i in range(6))
    s += rect(186, 50, 28, 14, W, 7) + rect(118, 296, 164, 40, A, 6)
    return s + "".join(rect(140 + i * 28, 336, 8, 34, W) for i in range(5))

def compresor():       # curva de transferencia: recta hasta el umbral y después 4:1
    s = rect(0, 0, 400, 400, C) + poli([(0, 400), (220, 180), (400, 135), (400, 400)], P)
    return s + linea([(220, 180), (400, 0)], W, 4) + linea([(0, 400), (220, 180), (400, 135)], D, 12) + circ(220, 180, 17, W)

def parlante():        # parlante de frente
    s = rect(0, 0, 400, 400, A) + circ(200, 200, 160, T) + circ(200, 200, 134, P) + circ(200, 200, 112, T) + circ(200, 200, 46, D) + circ(186, 186, 14, "#fff5")
    return s + "".join(circ(200 + 147 * math.cos(a), 200 + 147 * math.sin(a), 6, W) for a in [math.pi / 8 + i * math.pi / 4 for i in range(8)])

def mixer():           # tres canales con perillas y faders
    s = rect(0, 0, 400, 400, P)
    for i, (x, c, y, a) in enumerate([(85, W, 235, -60), (200, D, 285, 15), (315, A, 205, 70)]):
        s += perilla(x, 75, 30, a, c) + perilla(x, 150, 22, -a, W) + rect(x - 5, 200, 10, 160, T, 5)
        s += rect(x - 28, y + 7, 56, 30, "#0004", 4) + rect(x - 28, y, 56, 30, c, 4) + rect(x - 28, y + 13, 56, 4, T)
    return s
