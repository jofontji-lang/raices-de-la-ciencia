/* =====================================================================
   CONFIGURACIÓN DE LA WEB
   Este es el único archivo que hay que tocar para activar la venta,
   el correo y el boletín. Basta con rellenar las comillas vacías.
   Mientras un enlace esté vacío, su botón dice «Próximamente».
   ===================================================================== */
window.RAICES = {

  /* Enlaces de compra de «Etimologías matemáticas» */
  enlaces: {
    amazon_papel: "",   // ficha de Amazon de la tapa blanda
    kindle:       "",   // ficha de Amazon del ebook Kindle
    pdf:          "",   // producto en Payhip (PDF)
    google_play:  ""    // ficha en Google Play Libros
  },

  /* Precios que se muestran (texto libre). Vacío = «Precio por anunciar».
     Mientras no haya enlace de compra, el precio sale como «Precio previsto». */
  precios: {
    amazon_papel: "24,90 €",
    kindle:       "12,99 €",
    pdf:          "",
    google_play:  ""
  },

  /* PDF gratuito con un capítulo de muestra, por ejemplo "muestras/capitulo.pdf" */
  muestra: "muestras/capitulo-07-romper-separar-y-resolver.pdf",

  /* Correo público de contacto. Si se rellena, aparece en la página de
     contacto y el formulario abre el correo del visitante con el mensaje escrito. */
  correo: "",

  /* Dirección del formulario del boletín (Buttondown, MailerLite…).
     Si se rellena, el formulario envía ahí el correo del suscriptor. */
  boletin: "",

  /* Redes sociales (solo se muestran las que tengan enlace) */
  redes: {
    instagram: "",
    youtube:   "",
    tiktok:    "",
    bluesky:   "",
    x:         ""
  }
};
