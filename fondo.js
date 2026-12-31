// Fondo de puntos que se comporta como el aire con el sonido:
//  - alrededor del mouse se ve una zona de puntos, que lo acompaña
//  - al moverlo salen ondas suaves, que perturban esos puntos y siguen de largo
//  - al hacer clic, o al tocar la pantalla en el celular, sale una onda más fuerte,
//    que rebota en los bordes de la pantalla
//  - las ondas se suman: donde coinciden se refuerzan, y donde se oponen se cancelan
{
  // ---- Valores para jugar ----
  const SEPARACION = 20;    // distancia entre puntos, en píxeles
  const RADIO = 1.2;        // tamaño de cada punto
  const ZONA = 150;         // tamaño de la zona visible alrededor del mouse, en píxeles
  const VER_ZONA = 0.42;    // qué tan visibles son los puntos de la zona (0 a 1)
  const VER_ONDA = 0.6;     // qué tan visibles son los puntos de la onda (0 a 1)
  const EMPUJE = 9;         // cuánto se mueven los puntos, en píxeles
  const VELOCIDAD = 340;    // velocidad de la onda, en píxeles por segundo
  const LARGO = 150;        // longitud de onda, en píxeles
  const ANCHO = 55;         // cuánto ocupa el tren de ondas (si es muy largo, los clics seguidos se cancelan)
  const CADA = 200;         // cuánto hay que mover el mouse para emitir otra onda
  const ONDA_MOVER = { fuerza: 0.45, dura: 2.6, rebota: false };  // dura: en segundos
  const ONDA_CLIC = { fuerza: 1, dura: 5, rebota: true };
  const REBOTE = 0.8;       // cuánta energía queda después de cada rebote (0 a 1)
  const MAX_ONDAS = 40;     // tope de seguridad, muy por encima del uso normal

  const lienzo = document.createElement("canvas");
  lienzo.id = "fondo";
  lienzo.setAttribute("aria-hidden", "true");
  document.body.prepend(lienzo);
  const ctx = lienzo.getContext("2d");
  const quieto = matchMedia("(prefers-reduced-motion: reduce)");

  let ancho, alto, ondas = [], ultima = null, toque = null, animando = false, antes = 0;
  const mouse = { x: 0, y: 0, adentro: false };    // dónde está el mouse
  const zona = { x: 0, y: 0, luz: 0 };             // la zona lo sigue con un poco de retraso

  // Rebotes con "fuentes imagen", el mismo truco que se usa en acústica de salas:
  // el rebote en una pared es igual a otra onda que sale desde el otro lado, como en un espejo.
  function fuentes(ahora) {
    const lista = [];
    for (const o of ondas) {
      const s = Math.max(0, (ahora - o.t) / 1000);           // edad de la onda
      const amp = o.fuerza * (1 - s / o.dura), frente = s * VELOCIDAD;
      const xs = o.rebota ? [[o.x, 1], [-o.x, REBOTE], [2 * ancho - o.x, REBOTE]] : [[o.x, 1]];
      const ys = o.rebota ? [[o.y, 1], [-o.y, REBOTE], [2 * alto - o.y, REBOTE]] : [[o.y, 1]];
      for (const [x, gx] of xs) for (const [y, gy] of ys) {
        const lejosX = Math.max(-x, 0, x - ancho), lejosY = Math.max(-y, 0, y - alto);
        if (Math.hypot(lejosX, lejosY) > frente + ANCHO * 2) continue;   // todavía no entró a la pantalla
        const min = Math.max(0, frente - ANCHO * 2), max = frente + ANCHO * 2;
        lista.push({ x, y, amp: amp * gx * gy, frente, min2: min * min, max2: max * max });
      }
    }
    return lista;
  }

  function dibujar(ahora) {
    ondas = ondas.filter((o) => ahora - o.t < o.dura * 1000);
    ctx.clearRect(0, 0, ancho, alto);
    if (!ondas.length && zona.luz < 0.01) return;
    const lista = fuentes(ahora), k = 2 * Math.PI / LARGO;
    for (let y = SEPARACION / 2; y < alto; y += SEPARACION) {
      for (let x = SEPARACION / 2; x < ancho; x += SEPARACION) {
        const z = Math.hypot(x - zona.x, y - zona.y) / ZONA;
        let ver = z < 1.6 ? Math.exp(-z * z * 2) * zona.luz * VER_ZONA : 0;
        let dx = 0, dy = 0, suma = 0;
        for (const f of lista) {
          const rx = x - f.x, ry = y - f.y, r2 = rx * rx + ry * ry;
          if (r2 < f.min2 || r2 > f.max2) continue;          // la onda no está pasando por acá
          const r = Math.sqrt(r2) || 1, d = r - f.frente;
          const u = f.amp * Math.exp(-(d * d) / (ANCHO * ANCHO)) * Math.cos(k * d);
          suma += u;                                         // con signo: acá se produce la interferencia
          dx += (rx / r) * u; dy += (ry / r) * u;
        }
        const nivel = Math.min(1.4, Math.abs(suma));
        ver = Math.max(ver, nivel * VER_ONDA);
        if (ver < 0.015) continue;
        ctx.globalAlpha = Math.min(0.75, ver);
        ctx.beginPath();
        ctx.arc(x + dx * EMPUJE, y + dy * EMPUJE, RADIO * (1 + nivel * 0.35), 0, 7);
        ctx.fill();
      }
    }
  }

  // Solo se redibuja mientras algo se mueve: con el mouse quieto, no gasta nada
  function cuadro(ahora) {
    const paso = 1 - Math.exp(-Math.min(50, Math.max(0, ahora - antes)) / 90);
    antes = ahora;
    zona.x += (mouse.x - zona.x) * paso;
    zona.y += (mouse.y - zona.y) * paso;
    zona.luz += ((mouse.adentro ? 1 : 0) - zona.luz) * paso;
    dibujar(ahora);
    const llego = Math.hypot(mouse.x - zona.x, mouse.y - zona.y) < 0.3
      && Math.abs((mouse.adentro ? 1 : 0) - zona.luz) < 0.01;
    animando = ondas.length > 0 || !llego;
    if (animando) requestAnimationFrame(cuadro);
  }

  function animar() {
    if (animando) return;
    animando = true;
    antes = performance.now();
    requestAnimationFrame(cuadro);
  }

  function emitir(x, y, tipo) {
    ondas.push({ x, y, t: performance.now(), ...tipo });
    if (ondas.length > MAX_ONDAS) ondas.shift();
    animar();
  }

  function preparar() {
    const escala = Math.min(devicePixelRatio || 1, 2);
    ancho = innerWidth; alto = innerHeight;
    lienzo.width = ancho * escala; lienzo.height = alto * escala;
    ctx.scale(escala, escala);
    ctx.fillStyle = getComputedStyle(lienzo).color;          // el color sale de estilos.css
    dibujar(performance.now());
  }

  // Mover el mouse
  addEventListener("pointermove", (e) => {
    if (e.pointerType === "touch" || quieto.matches) return;
    if (!mouse.adentro) { zona.x = e.clientX; zona.y = e.clientY; }   // al entrar, aparece ahí mismo
    mouse.x = e.clientX; mouse.y = e.clientY; mouse.adentro = true;
    animar();
    if (ultima && Math.hypot(e.clientX - ultima.x, e.clientY - ultima.y) < CADA) return;
    if (ultima) emitir(e.clientX, e.clientY, ONDA_MOVER);
    ultima = { x: e.clientX, y: e.clientY };
  });
  document.documentElement.addEventListener("pointerleave", () => { mouse.adentro = false; ultima = null; animar(); });

  // Clic o toque. Si el dedo se desliza para bajar la página, no cuenta
  addEventListener("pointerdown", (e) => { toque = { x: e.clientX, y: e.clientY }; });
  addEventListener("pointercancel", () => { toque = null; });
  addEventListener("pointerup", (e) => {
    if (toque && !quieto.matches && Math.hypot(e.clientX - toque.x, e.clientY - toque.y) < 12) {
      emitir(e.clientX, e.clientY, ONDA_CLIC);
    }
    toque = null;
  });

  addEventListener("resize", preparar);
  new MutationObserver(preparar).observe(document.documentElement, { attributeFilter: ["class"] }); // cambio de tema
  preparar();
}
