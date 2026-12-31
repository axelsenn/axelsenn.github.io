// Fondo de puntos que ondula al mover el mouse, como el aire cuando pasa una onda sonora.
// Cada tanto, el mouse "emite" una onda circular que empuja los puntos y se va apagando.
{
  // ---- Valores para jugar ----
  const SEPARACION = 26;    // distancia entre puntos, en píxeles
  const RADIO = 1.1;        // tamaño de cada punto
  const EMPUJE = 7;         // cuánto se mueven los puntos, en píxeles
  const VELOCIDAD = 300;    // velocidad de la onda, en píxeles por segundo
  const DURACION = 1.5;     // segundos hasta que la onda se apaga
  const ANCHO = 48;         // ancho del frente de onda, en píxeles
  const CADA = 110;         // cuánto hay que mover el mouse para emitir otra onda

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
    ctx.beginPath();
    for (let y = SEPARACION / 2; y < alto; y += SEPARACION) {
      for (let x = SEPARACION / 2; x < ancho; x += SEPARACION) {
        let dx = 0, dy = 0, fuerza = 0;
        for (const o of ondas) {
          const s = Math.max(0, (ahora - o.t) / 1000);       // edad de la onda
          const rx = x - o.x, ry = y - o.y, r = Math.hypot(rx, ry) || 1;
          const d = (r - s * VELOCIDAD) / ANCHO;             // distancia al frente de onda
          if (d > 2 || d < -2) continue;
          const f = Math.exp(-d * d * 1.5) * (1 - s / DURACION);
          const e = EMPUJE * f * Math.cos(d * 2);
          dx += (rx / r) * e; dy += (ry / r) * e; fuerza += f;
        }
        const radio = RADIO + Math.min(fuerza, 1) * 0.9;
        ctx.moveTo(x + dx + radio, y + dy);
        ctx.arc(x + dx, y + dy, radio, 0, 7);
      }
    }
    ctx.fill();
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
    if (ondas.length > 8) ondas.shift();
    if (!animando) { animando = true; requestAnimationFrame(cuadro); }
  });
  addEventListener("resize", preparar);
  new MutationObserver(preparar).observe(document.documentElement, { attributeFilter: ["class"] }); // cambio de tema
  preparar();
}
