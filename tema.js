// Botón de la lunita: cambia entre "gris" y "oscuro".
// La web siempre arranca en claro. Si el visitante elige oscuro, se mantiene mientras navega
// en esa pestaña, y la próxima visita vuelve a empezar en claro.
const pagina = document.documentElement;

function ponerTema(tema) {
  pagina.classList.remove("gris", "oscuro");
  pagina.classList.add(tema);
}

// Al pasar de una página a otra: si ya había elegido un tema, se usa ese
try {
  const guardado = sessionStorage.getItem("tema");
  if (guardado === "gris" || guardado === "oscuro") ponerTema(guardado);
} catch (e) { /* el navegador no deja guardar: queda el tema inicial */ }

// Al apretar la lunita
document.addEventListener("click", (evento) => {
  if (!evento.target.closest("#luna")) return;
  const nuevo = pagina.classList.contains("oscuro") ? "gris" : "oscuro";
  ponerTema(nuevo);
  try { sessionStorage.setItem("tema", nuevo); } catch (e) { /* no se guarda, pero cambia igual */ }
});
