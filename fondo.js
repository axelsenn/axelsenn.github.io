// Fondo de puntos que se comporta como el aire con el sonido:
//  - alrededor del mouse se ve una zona de puntos, que lo acompaña:
//    el mouse ocupa un lugar y corre los puntos que tiene al lado, y si se mueve rápido genera ondas
//  - al hacer clic, o al tocar la pantalla en el celular, sale una onda que rebota en los bordes
//    y en el banner de contacto (en el inicio, en "Sobre mí", que es el primer bloque de color)
//  - al deslizar el dedo para bajar la página, sale una ondita suave donde se apoyó
//  - las ondas se suman: donde coinciden se refuerzan, y donde se oponen se cancelan
{
  // ---- Valores para jugar ----
  const SEPARACION = 20;    // distancia entre puntos, en píxeles
  const RADIO = 1.2;        // tamaño de cada punto
  const ZONA = 115;         // tamaño de la zona visible alrededor del mouse, en píxeles
  const VER_ZONA = 0.42;    // qué tan visibles son los puntos de la zona (0 a 1)
  const APARTAR = 8;        // cuánto corre el mouse a los puntos que tiene al lado, en píxeles
  const HUECO = 48;         // hasta qué distancia del mouse se nota ese corrimiento, en píxeles
  const RAPIDO = 1500;      // desde qué velocidad del mouse salen ondas, en píxeles por segundo
  const PAUSA = 260;        // tiempo mínimo entre esas ondas, en milisegundos
  const VER_ONDA = 0.6;     // qué tan visibles son los puntos de la onda (0 a 1)
  const EMPUJE = 9;         // cuánto se mueven los puntos, en píxeles
  const VELOCIDAD = 340;    // velocidad de la onda, en píxeles por segundo
  const LARGO = 150;        // longitud de onda, en píxeles
  const ANCHO = 55;         // cuánto ocupa el tren de ondas (si es muy largo, los clics seguidos se cancelan)
  const ONDA_RAPIDO = { fuerza: 0.5, dura: 3.5, rebota: false };    // dura: en segundos
  const ONDA_DESLIZAR = { fuerza: 0.5, dura: 2.2, rebota: false };
  const ONDA_CLIC = { fuerza: 1.4, dura: 5.5, rebota: true };
  const REBOTE = 0.8;       // cuánta energía queda después de cada rebote (0 a 1)
  const MAX_ONDAS = 40;     // tope de seguridad, muy por encima del uso normal

  const lienzo = document.createElement("canvas");
  lienzo.id = "fondo";
  lienzo.setAttribute("aria-hidden", "true");
  document.body.prepend(lienzo);
  const ctx = lienzo.getContext("2d");
  const quieto = matchMedia("(prefers-reduced-motion: reduce)");

  // El primer bloque de color de la página: tapa los puntos, así que para las ondas es una pared
  const bloque = document.querySelector("#sobre-mi, footer");

  let ancho, alto, piso, ondas = [], toque = null, animando = false, antes = 0;
  const mouse = { x: 0, y: 0, adentro: false };    // dónde está el mouse
  const zona = { x: 0, y: 0, luz: 0 };             // la zona lo sigue con un poco de retraso

  // Dónde está la pared de abajo: el borde del bloque si se ve en pantalla; si no, el borde de la pantalla
  function buscarPiso() {
    const y = bloque ? bloque.getBoundingClientRect().top : alto;
    return y > 0 && y < alto ? y : alto;
  }

  // Rebotes con "fuentes imagen", el mismo truco que se usa en acústica de salas:
  // el rebote en una pared es igual a otra onda que sale desde el otro lado, como en un espejo.
  function fuentes(ahora) {
    const lista = [];
    for (const o of ondas) {
      const s = Math.max(0, (ahora - o.t) / 1000);           // edad de la onda
      const amp = o.fuerza * (1 - s / o.dura), frente = s * VELOCIDAD;
      const oy = Math.min(o.y, piso);                        // si se toca el banner, sale desde su borde
      const xs = o.rebota ? [[o.x, 1], [-o.x, REBOTE], [2 * ancho - o.x, REBOTE]] : [[o.x, 1]];
      const ys = o.rebota ? [[oy, 1], [-oy, REBOTE], [2 * piso - oy, REBOTE]] : [[oy, 1]];
      for (const [x, gx] of xs) for (const [y, gy] of ys) {
        const lejosX = Math.max(-x, 0, x - ancho), lejosY = Math.max(-y, 0, y - piso);
        if (Math.hypot(lejosX, lejosY) > frente + ANCHO * 2) continue;   // todavía no entró a la pantalla
        const min = Math.max(0, frente - ANCHO * 2), max = frente + ANCHO * 2;
        lista.push({ x, y, amp: amp * gx * gy, frente, min2: min * min, max2: max * max });
      }
    }
    return lista;
  }

  let recorrido = 0, velocidad = 0, ultimaOnda = 0;   // para saber qué tan rápido va el mouse

  function dibujar(ahora) {
    ondas = ondas.filter((o) => ahora - o.t < o.dura * 1000);
    ctx.clearRect(0, 0, ancho, alto);
    if (!ondas.length && zona.luz < 0.01) return;
    piso = buscarPiso();                                     // cambia al bajar la página
    const empujon = APARTAR * zona.luz * (1 + 1.2 * Math.min(1, velocidad / RAPIDO));  // más rápido, empuja más
    const lista = fuentes(ahora), k = 2 * Math.PI / LARGO;
    for (let y = SEPARACION / 2; y < piso; y += SEPARACION) {
      for (let x = SEPARACION / 2; x < ancho; x += SEPARACION) {
        const z = Math.hypot(x - zona.x, y - zona.y) / ZONA;
        const cerca = z < 1.6 ? Math.exp(-z * z * 2) * zona.luz : 0;     // 1 = al lado del mouse
        let ver = cerca * VER_ZONA;
        let dx = 0, dy = 0, suma = 0;
        for (const f of lista) {
          const rx = x - f.x, ry = y - f.y, r2 = rx * rx + ry * ry;
          if (r2 < f.min2 || r2 > f.max2) continue;          // la onda no está pasando por acá
          const r = Math.sqrt(r2) || 1, d = r - f.frente;
          const u = f.amp * Math.exp(-(d * d) / (ANCHO * ANCHO)) * Math.cos(k * d);
          suma += u;                                         // con signo: acá se produce la interferencia
          dx += (rx / r) * u; dy += (ry / r) * u;
        }
        const lejos = Math.hypot(x - mouse.x, y - mouse.y) || 1;
        const aparta = lejos < HUECO * 3 ? empujon * Math.exp(-((lejos / HUECO) ** 2)) : 0;
        const nivel = Math.min(1.8, Math.abs(suma));
        ver = Math.max(ver, nivel * VER_ONDA);
        if (ver < 0.015) continue;
        ctx.globalAlpha = Math.min(0.85, ver);
        ctx.beginPath();
        ctx.arc(
          x + dx * EMPUJE + (x - mouse.x) / lejos * aparta,
          y + dy * EMPUJE + (y - mouse.y) / lejos * aparta,
          RADIO * (1 + nivel * 0.35), 0, 7);
        ctx.fill();
      }
    }
  }

  // Solo se redibuja mientras algo se mueve: con el mouse quieto, no gasta nada
  function cuadro(ahora) {
    const ms = Math.max(0, ahora - antes);                   // tiempo desde el cuadro anterior
    const paso = 1 - Math.exp(-Math.min(50, ms) / 40);
    antes = ahora;
    zona.x += (mouse.x - zona.x) * paso;
    zona.y += (mouse.y - zona.y) * paso;
    zona.luz += ((mouse.adentro ? 1 : 0) - zona.luz) * paso;
    if (ms > 0) {
      velocidad += (recorrido / ms * 1000 - velocidad) * (1 - Math.exp(-ms / 110));   // suavizada
      recorrido = 0;
    }
    if (velocidad > RAPIDO && ahora - ultimaOnda > PAUSA) {
      ultimaOnda = ahora;
      ondas.push({ x: mouse.x, y: mouse.y, t: ahora, ...ONDA_RAPIDO });
    }
    dibujar(ahora);
    const llego = Math.hypot(mouse.x - zona.x, mouse.y - zona.y) < 0.3
      && Math.abs((mouse.adentro ? 1 : 0) - zona.luz) < 0.01
      && velocidad < 5;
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
    else recorrido += Math.hypot(e.clientX - mouse.x, e.clientY - mouse.y);
    mouse.x = e.clientX; mouse.y = e.clientY; mouse.adentro = true;
    animar();
  });
  document.documentElement.addEventListener("pointerleave", () => { mouse.adentro = false; animar(); });

  // Clic o toque: onda fuerte. Deslizar el dedo: ondita suave
  function soltar(x, y, deslizo) {
    if (toque && !quieto.matches) {
      if (!deslizo) emitir(x, y, ONDA_CLIC);
      else if (toque.dedo) emitir(toque.x, toque.y, ONDA_DESLIZAR);
    }
    toque = null;
  }
  addEventListener("pointerdown", (e) => {
    toque = { x: e.clientX, y: e.clientY, dedo: e.pointerType === "touch" };
  });
  addEventListener("pointerup", (e) => {
    soltar(e.clientX, e.clientY, toque && Math.hypot(e.clientX - toque.x, e.clientY - toque.y) >= 12);
  });
  // El navegador avisa con "pointercancel" cuando el toque pasa a ser un deslizamiento
  addEventListener("pointercancel", () => soltar(0, 0, true));

  addEventListener("resize", preparar);
  new MutationObserver(preparar).observe(document.documentElement, { attributeFilter: ["class"] }); // cambio de tema
  preparar();
}
