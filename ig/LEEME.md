# Imágenes para Instagram — NO MEZCLAR CON `master`

Esta rama existe **solo** para alojar las imágenes de las publicaciones de
Instagram en una URL pública, que es lo único que acepta Buffer como origen de
un adjunto.

**Estas imágenes no forman parte de frandocencia.com.** GitHub Pages publica
`master`; esta rama no se sirve en el dominio, no aparece en el `sitemap.xml`
y ninguna página enlaza a ella.

## Qué son

Aquí hay **dos clases de imagen y no se tratan igual**. Antes de programar una
publicación hay que mirar cuál es, porque de eso depende la etiqueta de IA.

### 1 · Fotografías generadas con inteligencia artificial

`1-pizarra.jpg`, `2-carretilla.jpg`, `3-aula.jpg`, `4-certificado.jpg`

Recrean situaciones de un aula de formación para el empleo porque no se pueden
publicar fotos reales del alumnado sin su consentimiento.

Cada publicación que las usa lleva:

- la marca nativa de Instagram (`isAiGenerated` a `true` en Buffer), que
  muestra el aviso «Información de IA» sobre el propio post;
- un aviso en la segunda línea del pie, antes del corte de «… más».

### 2 · Viñetas de cómic generadas con IA

`comic/` — láminas y carruseles con su cara dibujada, estilo cómic, amarillo y rojo.

**Van con `isAiGenerated` a `true`**, igual que las fotos: están generadas con IA y
aparece él en ellas.

Las originales venían en formatos que Instagram maltrata. Lo que hay aquí ya está
preparado, todo a **1080 × 1350 (4:5)**:

- `20-ia-logistica.jpg`, `21-errores-carretilla.jpg`, `22-tres-errores-almacen.jpg`
  son láminas sueltas. Venían a 1055 × 1491, que Instagram recorta unos 86 px por
  arriba y por abajo y se come el titular. Se les ha añadido **margen negro de 69 px
  a cada lado** en vez de recortar, así que no se pierde nada.
- `car18/`, `car19/` y `car23/` son **carruseles**: una viñeta por diapositiva, con la
  cabecera repetida arriba y un contador abajo.

La razón del carrusel es que estas láminas, publicadas enteras, dejan el texto de los
bocadillos en unos 5 px en un móvil. Troceadas, el mismo texto sube a unos 11 px y se lee.

`car23` es la mejor de las tres: cinco viñetas, cabecera propia y el texto más grande en
origen. Sustituye a una versión anterior de la misma idea que estuvo aquí como `car17` y
que se retiró, porque sus viñetas eran apaisadas y ni troceadas pasaban de 6 px.

Dos erratas corregidas en las copias de aquí, que las originales traían: «CREBACIÓN DE
CONTENIDO FORMATIVO» en la lámina 20, y «Resolver incidencios» en la segunda viñeta de
`car23`. Esta última se arregló trasplantando la «a» de «demanda», tres líneas más arriba
en la misma pantalla, para no desentonar con la tipografía.
La corrección de una errata: la lámina 20 decía «CREBACIÓN DE CONTENIDO FORMATIVO» en
la pantalla de la cuarta viñeta. Está arreglada en la copia de aquí.

### 3 · Infografías

Tarjetas de 1080 × 1080 compuestas con HTML y capturadas con Chromium. Hay
**dos familias, y no se mezclan en la misma publicación**.

#### 3a · Estilo del sitio — para LinkedIn

`5-mf1005-cierre.png`, `6-mf0233-ofimatica.png`, `7-ofimatica-con-ia.png`,
`8-valor-anadido.png`, `9-credito-fundae.png`, `14-acreditar-linkedin.png`,
`17-coml20-linkedin.png`

Usan las tipografías y los colores del propio sitio: fondo `#010b1b`, cian
`#5dc8e1`, blanco `#f3f3f4`, gris `#9a9ea4` y verde `#93c761`, con un **margen
de 62 px** a cada lado, que es el de la tarjeta original del COMM0042.

El HTML de la `14` y el de la `17` están aquí al lado. Se componen con Chromium
a 1080 × 1080 y `device_scale_factor` 1.

**Las tipografías no están en esta rama**, sino en `assets/fonts/` de `master`,
y el HTML las pide en `fonts/…woff2`, relativo a `ig/`. Para componer hay que
hacer un enlace temporal y **no añadirlo al commit**:

    ln -sfn /home/user/fcopadilla/assets/fonts ig/fonts

Si falta, Chromium cae a las de sistema y la tarjeta sale con otra letra sin
avisar de nada. Se comprueba con `document.fonts.size`, que tiene que dar 5.

#### 3b · Azul marino y ámbar — para Instagram

`10-credito-fundae-instagram.png`, `11-metodologia-5-fases.png`,
`12-metodologia-instagram.png`, `13-mf1005-instagram.png`,
`15-modalidades-instagram.png`, `16-recurso-instagram.png`

Fondo en degradado de `#0C2140` a `#071324` con trama de puntos, ámbar
`#FBBF24`, tipografía Inter, **margen de 80 px** a cada lado y franja ámbar
inferior de 110 px.

**La plantilla está aquí desde el 28/12/2026**, en `_plantilla-instagram.html`,
con los marcadores `__PILDORA__`, `__T1__`, `__T2__`, `__LEDE__` y `__FILAS__`.
La `15` y la `16` se componen con ella y su HTML está al lado. Antes el HTML
vivía en el bloc de notas de la sesión y se perdió al reiniciarse el
contenedor, que es justo por lo que ahora se guarda aquí.

Dos cosas que cuestan un rato si no se saben:

- **Playwright ya no está en `python3.13`.** En este contenedor solo está el de
  Node: `require('playwright')` y `chromium.launch()` sin opciones, desde
  cualquier carpeta. No hace falta buscar el ejecutable con glob ni pasar
  `--no-sandbox`. La familia 3a, la de LinkedIn, sí se compuso con el de Python
  cuando existía.
- **La franja ámbar necesita `flex:0 0 110px`**, no `height:110px`. Con
  `height` el contenedor flex la encoge y se queda en 82 px.

Inter está instalada en el contenedor, así que basta con pedirla por nombre.
Se compone a 1080 × 1080 con `deviceScaleFactor` 1. Al terminar hay que mirar
tres medidas: márgenes de 80 px iguales a los dos lados, franja de 110 px
exactos y `document.body.scrollHeight` igual a 1080, que es lo que delata un
desbordamiento.

#### La regla que hay detrás

**Una imagen no sale dos veces.** Cuando una misma noticia va a las dos redes
—que es lo normal—, LinkedIn lleva la del punto 3a e Instagram la del 3b. El
crédito de FUNDAE se hizo así: `9-credito-fundae.png` en LinkedIn el 15/12/2026
y `10-credito-fundae-instagram.png` en Instagram el 17.

Las dos excepciones se corrigieron el 27/12/2026, cuando él lo pidió:
`11-metodologia-5-fases.png` salió en LinkedIn el 22/12 y el par de Instagram
del 29 iba a repetirla, así que ahora lleva la `12`; y `5-mf1005-cierre.png`
está en la publicación de LinkedIn del 7 de enero, así que la de Instagram del
8 lleva la `13`.

**Y tampoco se repite el texto.** Lo añadió él ese mismo día: «que no se repita
ni imagen ni post». Vale sobre todo cuando se escribe la versión de una red a
partir de la de la otra, que es cuando sale sola una paráfrasis. El primer
borrador de la `14` reaprovechaba cinco frases casi literales de la publicación
de Instagram del 12 de enero —la cafetería, el móvil, «no regalo aprobados»— y
hubo que rehacerlo entero con otro ángulo. La comprobación es barata: contar
las secuencias de cinco palabras que comparten los dos textos. Tienen que ser
cero.

**Estas van con `isAiGenerated` a `false`.** No son fotografías de nada: son
texto compuesto, igual que un cartel. Marcarlas como generadas con IA sería
avisar de algo que no ocurre y restar credibilidad al aviso cuando sí toca.

Tampoco llevan la línea de «escena simulada» en el pie.

## Regla

**No mezclar esta rama con `master` jamás.** Si estas imágenes acabaran en
`master` se publicarían en frandocencia.com, fuera de contexto y sin ninguna
de las dos etiquetas anteriores.
