# Raíces de la ciencia

Web de la serie «Raíces de la ciencia», de Josep Font Jiménez, y de su primer volumen,
*Etimologías matemáticas*.

Es una web estática (HTML, CSS y un poco de JavaScript, sin dependencias), pensada para
publicarse gratis con GitHub Pages. No usa cookies ni herramientas de seguimiento, y las
fuentes tipográficas están en el propio repositorio, así que no se conecta a Google.

## Cómo cambiar lo más habitual

Casi todo lo que cambiará con la publicación del libro está en un solo archivo:
[`assets/js/config.js`](assets/js/config.js).

- **Enlaces de compra** (Amazon tapa blanda, Kindle, PDF en Payhip y Google Play Libros):
  mientras un enlace esté vacío, su botón dice «Próximamente». Al pegar el enlace, el botón
  se activa solo.
- **Precios**: texto libre. Mientras no haya enlace de compra se muestran como «Precio previsto».
- **Capítulo de muestra**: ruta del PDF gratuito.
- **Correo de contacto** y **dirección del boletín**.

Se puede editar desde la propia web de GitHub (botón del lápiz) y, al guardar, la web se
actualiza en uno o dos minutos.

## Estructura

| Ruta | Página |
|---|---|
| `index.html` | Inicio |
| `libro/` | Ficha de *Etimologías matemáticas* y dónde comprarlo |
| `serie/` | La serie |
| `palabra/` | Palabra de la semana |
| `docentes/` | Para docentes |
| `autor/` | El autor |
| `contacto/` | Contacto y prensa |
| `explorador/` | Explorador de palabras (léxico del libro en `assets/datos/lexico.json`) |
| `muestra/` | Lector del capítulo 7 (páginas en `assets/img/muestra/`, PDF en `muestras/`) |
| `assets/css/` | Estilos (`estilo.css`) y fuentes (`fuentes.css`) |
| `assets/js/` | Configuración (`config.js`) y comportamiento (`web.js`) |

Las páginas HTML se generan con `python3 herramientas/generar.py`, que contiene los textos y
los dibujos compartidos (balanza, astrolabio); `herramientas/figuras.py` dibuja las curvas con nombre.
La portada (`assets/img/portada-*`) y los grabados de marca de agua (`assets/img/grabados/`) salen
del repositorio del libro (`img/portada_libro.jpg` e `img/ilus/`). Si se cambia un texto, conviene
cambiarlo en ese archivo y volver a ejecutarlo, para que no se pierda en la siguiente generación.

## Léxico del explorador

`assets/datos/lexico.json` se genera a partir de los capítulos LaTeX del libro (macros `\defitem` y `\raiz`):

    python3 herramientas/extraer_lexico.py RUTA/A/etimolog-as

No contiene nada que no esté en el libro. Si el libro cambia, se vuelve a ejecutar y se sube el JSON.

## Nuevos volúmenes

Los volúmenes de la serie están en la lista `VOLUMENES` de `herramientas/generar.py`. Al añadir uno o cambiar
su estado, se regenera la web y aparecen en la serie, la portada y el pie.

## Pendiente

- Foto y biografía ampliada del autor.
- Precios definitivos, enlaces de compra, correo público, herramienta del boletín y redes sociales (todo en `config.js`).
- Aviso legal y política de privacidad cuando haya formulario o venta directa.
- Dominio propio, si se quiere (por ejemplo, raicesdelaciencia.es).

## Publicar con GitHub Pages

En el repositorio: **Settings → Pages → Build and deployment → Source: Deploy from a branch**,
elegir la rama `main` y la carpeta `/ (root)`, y guardar. La web queda en
`https://jofontji-lang.github.io/raices-de-la-ciencia/`.
