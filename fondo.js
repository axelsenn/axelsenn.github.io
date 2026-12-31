// Fondo limpio: al mover el mouse sale una onda circular, como una onda sonora en el aire.
// Los puntos aparecen solo donde está pasando la onda y después se desvanecen.
{
  // ---- Valores para jugar ----
  const SEPARACION = 24;    // distancia entre puntos, en píxeles
  const RADIO = 1.3;        // tamaño de cada punto
  const EMPUJE = 5;         // cuánto se mueven los puntos, en píxeles
  const VELOCIDAD = 190;    // velocidad de la onda, en píxeles por segundo
  const DURACION = 1.7;     // segundos hasta que la onda se apaga
  const ANCHO = 42;         // ancho del frente de onda, en píxeles
  const CADA = 240;         // cuánto hay que mover el mouse para emitir otra onda
  const INTENSIDAD = 0.45;  // qué tan visibles son los puntos (0 = nada, 1 = a full)
  const MAX_ONDAS = 4;      // ondas al mismo tiempo

  const lienzo = document.createElement("canvas");
  lienzo.id = "fondo";
  lienzo.setAttribute("aria-hidden", "true");
  document.body.prepend(lienzo);
  const ctx = lienzo.getContext("2d");
  const quieto = matchMedia("(prefers-reduced-motion: reduce)");

  let ancho, alto, ondas = [], ultima = null, animando = false;

  function dibujar(ahora) {
    ondas = ondas.filter((o) => ahora - o.t < DURACION * 1000);
    ctx.clearRect(0, 0, ancho, alto);
    if (!ondas.length) return;
    for (let y = SEPARACION / 2; y < alto; y += SEPARACION) {
      for (let x = SEPARACION / 2; x < ancho; x += SEPARACION) {
        let dx = 0, dy = 0, fuerza = 0;
        for (const o of ondas) {
          const s = Math.max(0, (ahora - o.t) / 1000);       // edad de la onda
          const rx = x - o.x, ry = y - o.y, r = Math.hypot(rx, ry) || 1;
          const d = (r - s * VELOCIDAD) / ANCHO;             // distancia al frente de onda
          if (d > 1.8 || d < -1.8) continue;
          const vida = Math.min(1, s / 0.25) * (1 - s / DURACION); // entra y sale suave
          const f = Math.exp(-d * d * 1.5) * vida;
          const e = EMPUJE * f * Math.cos(d * 2);
          dx += (rx / r) * e; dy += (ry / r) * e; fuerza = Math.max(fuerza, f);
        }
        if (fuerza < 0.03) continue;                         // acá no pasa ninguna onda
        ctx.globalAlpha = fuerza * INTENSIDAD;
        ctx.beginPath();
        ctx.arc(x + dx, y + dy, RADIO, 0, 7);
        ctx.fill();
      }
    }
  }

  // Solo se redibuja mientras hay ondas: si el mouse está quieto, no gasta nada
  function cuadro(ahora) {
    dibujar(ahora);
    animando = ondas.length > 0;
    if (animando) requestAnimationFrame(cuadro);
  }

  function preparar() {
    const escala = Math.min(devicePixelRatio || 1, 2);
    ancho = innerWidth; alto = innerHeight;
    lienzo.width = ancho * escala; lienzo.height = alto * escala;
    ctx.scale(escala, escala);
    ctx.fillStyle = getComputedStyle(lienzo).color;          // el color sale de estilos.css
    dibujar(performance.now());
  }

  addEventListener("pointermove", (e) => {
    if (e.pointerType === "touch" || quieto.matches) return;
    if (ultima && Math.hypot(e.clientX - ultima.x, e.clientY - ultima.y) < CADA) return;
    ultima = { x: e.clientX, y: e.clientY };
    ondas.push({ x: e.clientX, y: e.clientY, t: performance.now() });
    if (ondas.length > MAX_ONDAS) ondas.shift();
    if (!animando) { animando = true; requestAnimationFrame(cuadro); }
  });
  addEventListener("resize", preparar);
  new MutationObserver(preparar).observe(document.documentElement, { attributeFilter: ["class"] }); // cambio de tema
  preparar();
}
