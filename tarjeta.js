// Da vuelta la tarjeta: adelante los datos, atrás el QR.
const tarjeta = document.querySelector(".tarjeta");
const boton = document.getElementById("girar");

function girar(verQR) {
  tarjeta.classList.toggle("girada", verQR);
  boton.textContent = verQR ? "Mostrar datos" : "Mostrar QR";
  // La cara que no se ve tampoco se puede tocar
  tarjeta.querySelector(".frente").inert = verQR;
  tarjeta.querySelector(".dorso").inert = !verQR;
}

boton.addEventListener("click", () => girar(!tarjeta.classList.contains("girada")));

// Si el link termina en #qr, se abre directo en el QR (para tenerlo a mano en una exposición)
if (location.hash === "#qr") girar(true);

// QR privado: el link termina en #tel=54911... y la tarjeta muestra ese celular.
// El número viene solo en el link: no está guardado en la web.
const tel = (location.hash.match(/^#tel=(\d{8,15})$/) || [])[1];
if (tel) {
  const argentino = tel.match(/^54911(\d{4})(\d{4})$/);
  const link = document.createElement("a");
  link.href = "tel:+" + tel;
  link.textContent = argentino ? `11 ${argentino[1]}-${argentino[2]}` : "+" + tel;
  document.querySelector(".datos").prepend(link);

  // "Guardar contacto" pasa a incluir el celular
  const guardar = document.getElementById("guardar");
  fetch(guardar.href).then((r) => r.text()).then((contacto) => {
    const completo = contacto.replace("END:VCARD", `TEL;TYPE=CELL:+${tel}\r\nEND:VCARD`);
    guardar.href = URL.createObjectURL(new Blob([completo], { type: "text/vcard" }));
    guardar.download = "axel-senn.vcf";
  }).catch(() => { /* sin conexión: queda el contacto sin celular */ });
}
