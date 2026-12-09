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

### 2 · Infografías

`5-mf1005-cierre.png`, `6-mf0233-ofimatica.png`, `7-ofimatica-con-ia.png`,
`8-valor-anadido.png`

Tarjetas de 1080 × 1080 compuestas con HTML y capturadas con Chromium. Usan las
tipografías y los colores del propio sitio: fondo `#010b1b`, cian `#5dc8e1`,
blanco `#f3f3f4`, gris `#9a9ea4` y verde `#93c761`, con un **margen de 62 px**
a cada lado, que es el de la tarjeta original del COMM0042.

**Estas van con `isAiGenerated` a `false`.** No son fotografías de nada: son
texto compuesto, igual que un cartel. Marcarlas como generadas con IA sería
avisar de algo que no ocurre y restar credibilidad al aviso cuando sí toca.

Tampoco llevan la línea de «escena simulada» en el pie.

## Regla

**No mezclar esta rama con `master` jamás.** Si estas imágenes acabaran en
`master` se publicarían en frandocencia.com, fuera de contexto y sin ninguna
de las dos etiquetas anteriores.
