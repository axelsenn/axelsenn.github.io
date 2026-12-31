// Botón de la lunita: cambia entre "gris" y "oscuro" y recuerda lo que eligió el visitante.
const pagina = document.documentElement;

function ponerTema(tema) {
  pagina.classList.remove("gris", "oscuro");
  pagina.classList.add(tema);
}

// Al entrar: si ya había elegido un tema, se usa ese
try {
  const guardado = localStorage.getItem("tema");
  if (guardado === "gris" || guardado === "oscuro") ponerTema(guardado);
} catch (e) { /* el navegador no deja guardar: queda el tema inicial */ }

// Al apretar la lunita
document.addEventListener("click", (evento) => {
  if (!evento.target.closest("#luna")) return;
  const nuevo = pagina.classList.contains("oscuro") ? "gris" : "oscuro";
  ponerTema(nuevo);
  try { localStorage.setItem("tema", nuevo); } catch (e) { /* no se guarda, pero cambia igual */ }
});
