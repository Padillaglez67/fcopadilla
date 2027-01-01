# frandocencia.com

Web personal de **Francisco Javier Padilla González**, docente de Formación
Profesional para el Empleo en Tenerife. HTML estático, sin framework ni build.
GitHub Pages la publica desde `master`; el `CNAME` apunta a frandocencia.com.

Su finalidad es que un centro de formación encuentre, en un minuto, si puede
ponerle delante de un módulo concreto y con qué papel lo justifica. Todo lo que
se escriba aquí tiene que servir a eso.

---

## 1 · Protección de datos. Esto no se negocia

**Nunca publicar** en la web, en redes ni en ningún material:

- DNI o NIE
- Número de la Seguridad Social
- Dirección postal completa ni código postal
- Teléfono fijo
- Periodos de desempleo, ni nada de lo que puedan deducirse

El **NIF aparece solo** en `aviso-legal.html` y en `privacidad.html`, porque la
LSSI lo exige. En ningún otro sitio.

Sus contratos, nóminas y resoluciones contienen varios de esos datos. Se pueden
**leer** para verificar fechas, códigos y horas; **no se copian** a la web ni al
historial de commits.

Tampoco se publican **fotos reales de su alumnado**: no hay consentimiento. Las
imágenes de aula que se usan en redes son generadas con IA y van etiquetadas
como tales.

## 2 · No inventar. Preguntar

**No añadas ningún dato que no esté en la fuente que te han dado.** Si falta uno
—un código de expediente, unas horas, una fecha— se pregunta. No se deduce, no
se completa «por lógica» y no se rellena de memoria.

Orden de autoridad cuando dos documentos se contradicen:

1. La resolución o el anexo oficial del organismo (SCE, SEPE, Ministerio)
2. El programa oficial de la especialidad o certificado
3. Lo que él confirme por escrito
4. Lo que ya dice la web

Si la web dice algo distinto de los tres primeros, **manda el documento y se
corrige la web**.

## 3 · Cómo se nombran las cosas

- En materiales públicos firma **Francisco J. Padilla** o **Francisco Padilla**.
  No «Fran Padilla».
  *(Decidido el 30/11/2026: «Fran Padilla» sale también del `alternateName` del
  JSON-LD de `index.html`. La norma no tiene excepciones.)*
- El **correo público es `frandocencia67@gmail.com`**, el que va con el dominio.
  `padillaglez@gmail.com` es su cuenta de GitHub y no aparece en la web.
- **Nunca se nombra a la cooperativa** donde trabajó. Se dice «una cooperativa
  farmacéutica de Tenerife» o «distribución farmacéutica».
- Se distingue siempre entre:
  - **acreditación del SCE** — verificado para impartir
  - **especialidad impartida** — la ha dado, con expediente
  - **horas certificadas** — hay informe firmado del SCE que las acredita
  Escribir «certificadas» sin informe firmado es afirmar un papel que no existe.
- **«Certificado de profesionalidad» y «certificado profesional» no son lo
  mismo, y los dos son correctos en su sitio.** Sus **nueve acreditaciones son
  del Servicio Canario de Empleo** y lo son de **certificados de
  profesionalidad**: ahí no se toca el nombre. Cuando la acción formativa la
  convoca **Educación**, con el **Real Decreto 659/2023**, esa misma formación
  se llama **certificado profesional** y se ordena por **grados**. La edición
  del MF1005_3 que impartió en ICADEPRO, de noviembre y diciembre de 2026, fue
  un **certificado profesional de Grado C**; así lo dice su acta de evaluación
  final. Él lo confirmó el 14/12/2026. **No se renombra la web entera:** cada
  sitio lleva el nombre que le toca.
- **«FCT» no es el nombre del módulo de prácticas de sus certificados.** Son
  tres regímenes con tres nombres, y cada uno vale solo en el suyo:
  - **FP reglada**, antes de la LO 3/2022: **FCT**, formación en centros de
    trabajo. **Él no ha hecho ninguna**, así que esta palabra no va en su web.
  - **Certificados de profesionalidad**, RD 34/2008 art. 5 bis, desarrollado
    por la Orden ESS/1897/2013: **módulo de formación práctica en centros de
    trabajo**, también llamado de prácticas profesionales no laborales. **Es el
    suyo**: las de Última Informática (IFCT0209, 2017) y las de Héctor Móviles
    (telefonía y redes locales, 2016).
  - **Certificados profesionales**, RD 659/2023: **formación en empresa u
    organismo equiparado**, con siglas distintas según la comunidad —FEOE,
    FFEOE en Andalucía, FEM en Cantabria—.
  **Lo decidido el 1/01/2027, y no se cambia:** en la web se escribe
  **«prácticas en empresas (FCT)»**, con el nombre largo de la norma detrás
  donde hay sitio. Él pidió que se verificara en el BOE, se verificó por
  búsqueda web —`boe.es` sigue bloqueado (§8)— y salió que FCT es el término de
  la FP reglada; se le dijo, y aun así lo quiso. Tiene su razón: **en las
  academias «FCT» es como se llama a eso de hecho**, y el CV lo lee gente de
  academia. El nombre de la norma va al lado, así que quien vaya al real
  decreto también lo encuentra. **No le quites el «(FCT)» creyendo que lo
  corriges.**
- **La fecha de cierre de un acta la pone el centro, no él.** Él firma con
  certificado digital y lo que consta es la fecha de la firma. Una casilla de
  cierre en blanco no es un fallo suyo y no hay que avisarle de ella.

## 4 · Datos verificados del perfil

- **El currículo de enero de 2027 es la referencia del perfil.** Ante cualquier
  duda sobre su trayectoria, sus horas o sus acreditaciones **se mira primero
  ese currículo**, y solo si un documento oficial lo contradice se aplica el
  orden de autoridad del §2. Lo decidió él el 1/01/2027, el día que se cotejó
  entero contra el informe de vida laboral, el Informe Global de FUNDAE, su
  informe de actualización curricular al SCE y las cinco facturas.
  El fuente es `assets/docs/cv/index.html`. **El PDF no entra en el
  repositorio** —está en `.gitignore`— porque GitHub Pages lo serviría y Google
  volvería a indexar una URL del currículo, que es la que se pidió retirar de
  Search Console. Se genera y se le entrega aparte, con el Playwright de Node:
  8,5 × 11 pulgadas, `printBackground`, márgenes a cero y `preferCSSPageSize`.
  **Tiene que seguir entrando en una sola página**, que son 1.056 px de alto
  renderizado; si al añadir algo pasa de ahí, se recorta antes de darlo por
  bueno. Al tocarlo hay que actualizar también el pie, que dice el mes.
- **9 acreditaciones docentes** del Servicio Canario de Empleo: COML0110,
  COML0309, COML0210, COML0209, COML0109, ADGG0208 (solo el módulo MF0233_2),
  COML20, COML0008 y COMM0042.
- **13 módulos formativos.** El MF1005_3 se repite en tres certificados.
- **No está acreditado para el MF1006_2** de inglés profesional. Se dice de
  frente; no se omite.
- **COML0008: dos fechas, y las dos son ciertas.** Se solicitó el 5/01/2026 y la
  Subdirección de Formación la **denegó el 12/01/2026**. Él recurrió en alzada el
  27/01/2026, y la Dirección del SCE **estimó el recurso**: esa resolución se
  **firmó el 12/02/2026** y se **registró el 18/02/2026 con el número 1133/2026**.
  La web da la fecha de firma y añade la del registro; su informe al SCE da la del
  registro. **No es una contradicción y no hay que preguntársela.**
  *(Comprobado el 29/12/2026 sobre el PDF registrado que le envió el SCE, no sobre
  una copia. Ese PDF lleva su NIF: se lee, no se copia.)*
- **Asesor y evaluador del PEAC** en el estándar ECP0432_1 desde junio de 2026.
- **31 años en logística de almacén**, de 1990 a 2021, en un alta continua.
  Docente desde 2023.
- **Su vida laboral empieza el 1 de marzo de 1990, no en 1989.** Informe de la
  Tesorería General emitido el 1/01/2027: **13.837 días en alta, 37 años, 10
  meses y 19 días**; descontados 539 de pluriempleo, **13.298 computables, 36
  años, 4 meses y 29 días**. El alta más antigua de todo el informe es la de la
  cooperativa farmacéutica, del 1/03/1990, y dura 11.530 días: de ahí salen los
  31 años y 7 meses que la web redondea a 31.
  **El 37 de la web es correcto** —lo dan tanto los días en alta como el
  calendario desde 1990— y **será 38 el 1 de marzo de 2028**, no antes. El
  1/01/2027 había una tarea programada para ponerlo en 38 ese mismo día; se
  paró.
  *(Corregido el 1/01/2027: las fichas decían «desde 1989». Ese año es el del
  curso de Vendedor de Comercio del Ministerio de Trabajo, 200 h, y **Galerías
  Preciados fueron las prácticas de ese curso, no un contrato** —él lo confirmó
  ese día—. Por eso salió del apartado de trayectoria del currículo y pasó a
  figurar junto al curso. El rango «Formación complementaria · 1989 — 2025» sí
  es correcto y no se toca.)*
  Ese informe lleva su DNI, su número de la Seguridad Social, su domicilio y su
  teléfono, nombra a la cooperativa y recoge periodos de subsidio: se lee, no se
  copia, y de los periodos no se publica nada de lo que puedan deducirse.
- **COML20: 250 horas certificadas** por informe firmado del Servicio Canario
  de Empleo de 13/12/2026. Son dos ediciones de 125 h, y **cada una con un
  centro distinto**: el curso 25-38/007516 con ICADEPRO SL Unipersonal, del
  21/04 al 29/05/2026, y el 25-38/008312 con **Proyectos Empresariales
  Canarios, S.L.**, del 05/10 al 09/11/2026. Él lo confirmó el 13/12/2026.
  Los dos cursos duran 135 h: las otras 10 son formación transversal ajena al
  COML20, así que **la especialidad son 125, no 135**.
  *(Corregido el 13/12/2026: la web daba los dos cursos a ICADEPRO, ponía el
  4 de noviembre como fin del segundo y solo contaba 125 horas certificadas.)*
  Ese informe lleva su DNI: se lee, no se copia.
- **FUNDAE, como formador o tutor: 25 acciones formativas y 270 horas de
  tutoría**, 230 presenciales y 40 en teleformación. De ellas, **16 de
  carretillas elevadoras, 120 horas**. Contadas una a una sobre el «Informe
  Global» de la Fundación Estatal, apartado FORMADOR Y/O TUTOR. No confundirlo
  con el apartado PARTICIPANTE del mismo informe, que son 8 acciones y es
  formación que recibió él, no que impartiera.
  *(Corregido el 1/01/2027, y esto deja sin efecto todo lo que esta ficha decía
  antes sobre 30 y 400. **El 30 y el 400 no aparecen en ninguna página del
  informe.** Sumaban al 25/270 las tres ediciones del COML019PO y las dos del
  COMT07, que no van por FUNDAE. Confirmado por tres vías: el PDF del informe
  leído entero, la suma entrada por entrada, y el apartado 6 del informe de
  actualización curricular que él mandó al SCE el 18/12/2026, que dice «25
  acciones impartidas o tutorizadas y 270 horas de tutoría» y lo desglosa por
  años —2026: 4 y 34 · 2025: 8 y 78 · 2024: 13 y 158—. **El 400 no se puede
  sostener ni reatribuyendo esas cinco ediciones**: las tres del COML019PO no
  tienen alta en la vida laboral, ni entrada en FUNDAE, ni factura, ni acta; el
  propio informe al SCE pide solicitarlas.)*
  *(Lo detectó Kai el 1/01/2027. Se equivocó en dónde: dijo que la portada
  estaba bien y fallaba `cursos.html`, y en realidad las dos estaban mal. El
  único sitio que ya daba bien la cifra grande era el CV.)*
  **Cómo se metió el 30, para no repetirlo.** El 9/12/2026 se «corrigieron» dos
  publicaciones que decían 25 poniéndoles 30; el 15/12 se volvió a hacer sobre
  el post vivo de LinkedIn; y el 19/12 se cambió la portada de 25/270 a 30/400
  creyendo que el 25 solo valía en el currículo. **Las tres veces se corrigió
  hacia el dato falso**, y cada una dejó escrita una nota que reforzaba la
  siguiente. La cifra nunca se volvió a contar sobre el PDF hasta el 1/01/2027.
  Si alguna vez parece que el 25 está mal, **se cuenta el informe otra vez antes
  de tocar nada**, no se mira lo que dice esta ficha.
  **Hay dos publicaciones vivas con el 30 y no se pueden arreglar**: la de
  Instagram del 17/12/2026 y la de LinkedIn que él republicó a mano el
  15/12/2026. Las nuevas llevan 25 y 270.
  Ese informe lleva su NIF y nombra a la cooperativa: se lee, no se copia.
- **Carretillas, en total: 19 acciones formativas y 144 horas**, de noviembre
  de 2024 a noviembre de 2026. **120 h en 16 acciones están en el informe de
  FUNDAE**; las otras **24 h, en 3 acciones, van por factura y no por FUNDAE**:
  20 h de Seguridad y manipulación de cargas y 1 h de reciclaje con **ESCOLA**
  (2025), y 3 h con **Formación Global de Calidad** (noviembre de 2026). Salen
  de cinco facturas que él revisó el 15/12/2026 y confirmó por escrito que las
  20 h de ESCOLA son de carretillas. **No se publican las fechas de día de las
  de ESCOLA**: el mes nunca llegó a confirmarse, y esos días coinciden con las
  190 h de Ofimática en Vilaflor. Con el año basta.
- **Los nombres de las empresas cliente no se publican.** En las facturas
  aparecen las empresas a cuya plantilla formó. Son terceros que no han dado
  permiso, y a un centro no le aportan nada. Se nombra al centro que contrata
  —Modus, Urbiola, Kala, ESCOLA, Formación Global de Calidad—, nunca al cliente.

## 5 · Flujo de trabajo

**Rama y visto bueno.** Se trabaja en `claude/custom-website-creation-1bsamr`.
Nada llega a `master` sin que él lo apruebe. Sin excepciones, por pequeño que
sea el cambio.

**No se archiva ninguna sesión. Nunca, y tampoco se pregunta si archivarla.**
Lo dijo él el 1/01/2027 con esas palabras: «nunca archives ninguna sesión». No
hay excepción por sesión terminada, vacía ni duplicada. Al cerrar un trabajo se
resume lo hecho y se para ahí; `archive_session` no se llama.

**Auditoría antes de mezclar.** Está en la skill `auditoria-web`:

```bash
python3.13 -I .claude/skills/auditoria-web/scripts/auditoria.py
```

Tiene que dar **0 fallos y 0 avisos**. Si no, se arregla antes.

Si eso da **`ModuleNotFoundError: No module named 'playwright'`**, la sesión no
arrancó en el entorno `fcopadilla` y le falta la dependencia (§8). Se instala y
se repite:

```bash
python3.13 -m pip install --break-system-packages \
  "playwright==$(node -e "console.log(require('playwright/package.json').version)")"
```

**El `sitemap.xml` se actualiza a mano.** Cada página que se toca necesita su
`<lastmod>` al día. El script avisa si falta, pero no si está desactualizado.

## 6 · Nada de pagos

**Prohibido contratar, suscribir o pagar nada, en ningún sitio.** Si una
funcionalidad requiere plan de pago, se dice y se busca otra vía gratuita. Ya ha
pasado con el primer comentario de Buffer y con los vídeos de Canva: se
descartaron, no se pagaron.

## 7 · No actuar en su nombre sin permiso

No se publica en sus redes, no se envían correos y no se contesta a nadie en su
nombre salvo que lo pida para ese caso concreto. Preparar y dejar listo, sí;
enviar por iniciativa propia, no.

Lo que ya está programado en Typefully (LinkedIn) y Buffer (Instagram) lo
aprobó él publicación por publicación.

**Son dos redes, siempre las dos.** Cualquier comprobación, recuento o informe
de redes sociales cubre **LinkedIn (Typefully) e Instagram (Buffer)**, no una
sola. Mirar únicamente la que acaba de publicar deja la mitad sin revisar, y la
mitad sin revisar es donde se esconde el fallo.

**En la cola puede haber publicaciones que esta sesión no escribió.** Las
programa otra sesión, o él. Al revisar no basta con mirar la fecha: hay que
**leer el texto entero de lo que aún no ha salido** y pasarle las normas del
§9 igual que si fuera recién escrito. El 9/12/2026 apareció así un par
LinkedIn + Instagram del 8/12 con ocho tildes y eñes rotas dentro de la
negrita, y con una cifra equivocada. Nada de eso avisa solo.

En Typefully hay que distinguir `scheduled` de `planned`: una publicación
`planned` tiene fecha pero **no se publica sola** hasta que se confirma. Pasada
su fecha no da error, simplemente no ha salido. Hay que comprobarlo a propósito
porque no avisa.

**Tope de 7 publicaciones al mes en LinkedIn.** Decidido por él el 4/12/2026.
El plan gratuito de Typefully tiene un límite mensual que **no se puede
comprobar**: no hay contador de publicaciones en la aplicación —en Ajustes y
Facturación solo se ve el consumo de IA— y las fuentes de fuera dicen unas 10
al mes y otras 15. Siete deja margen de sobra bajo cualquiera de las dos
cifras. Antes de programar nada en LinkedIn, **se cuentan las que ya hay ese
mes**, publicadas y programadas, y si la nueva llega a ocho, no se programa:
se propone otra fecha.

Instagram es distinto y no tiene ese problema: Buffer gratuito permite **10 en
cola por canal a la vez, no al mes**, y el hueco se libera en cuanto una sale.
A dos por semana no se toca nunca ese tope.

**Fotos con IA contra infografías en Instagram.** Medido el 15/12/2026 sobre
la tanda que arrancó el 23/11. Van por delante las **fotos generadas con IA**:
48,5 vistas, 19 personas y 2 reacciones de media, contra 30,3 vistas, 13,3
personas y 0,3 reacciones de las infografías. Y eso con las infografías
llevando de media más días publicadas, que juega a su favor.
**No es concluyente**: son dos publicaciones contra tres, con 11 a 21 personas
alcanzadas, donde un solo «me gusta» mueve la interacción seis puntos, y el
tema cambia a la vez que la imagen —«Tres errores» es un gancho y «los trece
módulos» una lista densa—. Lo decidido el 15/12/2026: **se sigue alternando y
se vuelve a medir a finales de enero de 2027**, con cinco o seis de cada. Con
11 a 21 personas por publicación, lo que de verdad mueve la aguja no es el
tipo de imagen sino el tamaño de la cuenta.

**Ninguna publicación sale sin imagen. Es prioritario.** Lo decidió él el
15/12/2026, el día que una de LinkedIn salió con el `media_ids` vacío. En
Typefully la imagen va en `media_ids` del post, y se sube con
`create_media_upload` más un `PUT` del fichero en crudo —sin cabeceras, con
`curl -T`, o da `403 SignatureDoesNotMatch`— y se espera a que
`get_media_status` diga `ready`. En Buffer va en `assets`. **Una vez publicada,
a una entrada de LinkedIn ya no se le puede añadir imagen**: o se borra y se
vuelve a poner, perdiendo las reacciones y el enlace, o se mete la imagen en un
comentario. Por eso se mira antes, no después.

**Antes de que salga nada, se repasa entero.** Las dos redes, publicación por
publicación, y de cada una: que lleve imagen con su texto alternativo; que las
cifras cuadren con el §4; que la negrita no tenga tildes rotas, con
`python3 -I .claude/scripts/negrita.py check`; que las fechas y los códigos
estén bien; que la imagen no se haya usado ya; y si lleva primer comentario,
que también. No vale mirar solo lo que se acaba de escribir: cuenta todo lo que
aún no ha salido.

**Ninguna imagen se repite entre publicaciones.** Lo pidió él el 27/12/2026, al
ver que la tarjeta de las cinco fases iba a salir dos veces: en LinkedIn el 22
de diciembre y en Instagram el 29. Cada publicación lleva la suya, **también
cuando las dos redes cuentan lo mismo**, que es justo donde se cuela la
repetición, porque el par se escribe de una vez. Ya se hizo bien con el crédito
de FUNDAE, que tiene una tarjeta para LinkedIn (`ig/9-credito-fundae.png`) y
otra distinta para Instagram (`ig/10-credito-fundae-instagram.png`). Antes de
dar por buena una cola hay que comparar la imagen de cada pendiente con las que
ya salieron en **las dos redes**, no solo en la suya.

**Y tampoco se repite el texto.** Lo añadió él ese mismo 27/12/2026, con las
mismas palabras: «que no se repita ni imagen ni post». La trampa está en
escribir la versión de una red mirando la de la otra: sale una paráfrasis que
parece nueva y no lo es. Ese día pasó con la publicación de LinkedIn del 11 de
febrero, escrita a partir de la de Instagram del 12 de enero: repetía cinco
frases casi literales —la cafetería, el móvil, «no regalo aprobados»— y hubo
que rehacerla entera con otro ángulo. **Dos redes que cuentan el mismo tema
necesitan dos textos distintos, no dos redacciones del mismo.** La
comprobación es barata: contar las secuencias de cinco palabras que comparten
los dos textos, y exigir cero.

**Lo ya publicado no se arregla, pero cuenta para no repetirse.** Él lo dejó
dicho el 1/01/2027: «las publicaciones anteriores a hoy ya están publicadas y
ya no tienen remedio, y no debemos repetir ni publicaciones, ni imágenes
iguales ni post iguales». Son dos cosas y las dos importan. Una: de lo que ya
salió **no se propone ninguna corrección**; se da por cerrado, como las dos
publicaciones con el 30. Otra: **el histórico entero es la lista contra la que
se comprueba** si algo se repite, no solo lo que sigue en cola. Ahí se falló el
27/12/2026 —se comparó cada pareja contra su pareja y se escapó la del 14 de
enero, porque su mitad de Instagram ya estaba publicada y no figuraba en la
cola—. **Se compara contra todo lo publicado en las dos redes, no contra lo
pendiente.**

*(Caso resuelto el 1/01/2027, y sirve de patrón: la pieza de Canva «Tres
errores que veo en todos los almacenes», diseño `DAHb1HmOuM8`, llevaba meses
sin programar porque sus tres puntos ya habían salido en la publicación de
Instagram del 1 de diciembre. No se podía publicar y tampoco había que tirarla:
se reaprovechó la maqueta con un tema verificado y sin usar —los tres nombres
del módulo de prácticas según el régimen, §3—, y se retituló «Los tres nombres
de las prácticas · FPE». **Queda preparada y sin programar**, como manda este
apartado. Una pieza que no puede publicarse por repetida se reescribe; no se
programa «total, es de otra red».)*

**La tarea semanal de los lunes prepara, no programa.** El 21/12/2026 programó
por su cuenta un par para el día siguiente, contra su propia instrucción, y lo
hizo con **cuatro tildes rotas en la negrita** —la ú y la ñ de «Se evalúa el
desempeño», la ó y la í de «documentación» y «auditoría»—, **sin imagen en
LinkedIn**, **sin primer comentario** y doblando día en Instagram. Además subió
la imagen al Drive de Fran **compartida con enlace público** para que Buffer la
recogiera. Todo se corrigió ese mismo día y el encargo de la tarea se reescribió
con esas prohibiciones por delante. **Lo que salga de ahí se repasa entero
antes de darlo por bueno.**

**Hay semanas en las que no se prepara nada, y es el resultado correcto.**
Decidido el 27/12/2026. En LinkedIn publica un jueves por semana, así que la
tarea de los lunes mira **primero** qué jueves están libres: si el primero libre
está a **más de tres semanas vista**, esa semana no prepara nada y lo dice en
una línea. Preparar con seis semanas de antelación deja la actualidad vieja
antes de salir y amontona material sin hueco. Con el calendario del 27/12/2026
—los cuatro jueves de enero ocupados, y el 11 de febrero ocupado también desde
esa tarde, con la publicación de «lo que un certificado hace y lo que no»— el
primer jueves libre es el **18 de febrero**, así que quedan sin preparar el 28
de diciembre y el 4, 11, 18 y 25 de enero. El tope de 7 al mes sigue valiendo:
son dos límites distintos y se cumplen los dos.

Ese calendario es una foto de un día, no una verdad: **la tarea lo comprueba
con `list_drafts` antes de usarlo.** En Typefully solo existe lo que ya está
creado, y hay jueves que están apalabrados en una tarea programada sin que
Typefully lo sepa todavía. El 21 y el 28 de enero y el 4 de febrero son de
esos: los crea la tarea del 15 de enero, y hasta que no corra figuran libres.

**Typefully sí deja subir imágenes desde aquí.** Esa sesión dijo que su
servidor de subida estaba bloqueado; no lo está. `create_media_upload` y luego
un `PUT` del fichero en crudo con `curl -T` funcionan: probado el 15 y el
21/12/2026. Si una publicación de LinkedIn va sin imagen, no es por la
herramienta.

## 8 · Entorno

- **Playwright de Python no viene en el contenedor.** Lo estuvo en
  `python3.13`; el 28/12/2026 se comprobó que había desaparecido de 3.11, 3.12
  y 3.13, y que `python3` ya es 3.13 y no 3.11. Sin él la auditoría no arranca,
  así que la puerta obligatoria del §5 estaba de hecho cerrada.
- **Desde el 28/12/2026 lo instala el guion de arranque del entorno
  `fcopadilla`**, en la misma versión que el de Node. Esa coincidencia es
  obligatoria: con `playwright==1.63.0` el navegador que busca es
  `chromium-1243`, que es el que hay; con otra versión intentaría descargarse
  uno. Por eso el guion lee la versión de Node en vez de fijarla.
- **Solo corre si la sesión arrancó en `fcopadilla`.** Si arrancó en `Default`,
  no está, y hay que instalarlo a mano con el comando del §5. Cambiar de
  entorno a mitad de sesión **no** lo instala: eso mueve la red, no la máquina.
- **`PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers` ya viene puesta** en el
  contenedor. No hay que pasarla ni localizar el ejecutable con glob.
- **El de Node está siempre**, y es con el que se componen las tarjetas:
  `require('playwright')` y `chromium.launch()` sin opciones, desde cualquier
  carpeta y sin `--no-sandbox`.
- **Qué se alcanza depende del entorno, y conviene arrancar en `fcopadilla`.**
  Las sesiones arrancan en `Default`, que solo permite
  `export-download.canva.com`: desde ahí **frandocencia.com está bloqueada** y
  el sitio solo se puede mirar sirviéndolo en local, que es lo que hace la
  auditoría. El entorno `fcopadilla`, el guardado para este repositorio,
  permite `frandocencia.com`, `www.frandocencia.com` y
  `padillaglez67.github.io`, y además trae el guion que instala Playwright.
  **Elegirlo al abrir la sesión ahorra las dos cosas.**
- **Una sesión ya arrancada sí se puede mover de entorno**, al contrario de lo
  que decía aquí: `switch_environment` en modo `network_only` cambia la red en
  segundos, con un aviso que él aprueba. Lo que **no** hace es cambiar la
  máquina, así que el guion de arranque no se ejecuta y las variables del
  entorno nuevo no se aplican hasta que la máquina se reemplaza.
- **`boe.es` está bloqueado en los dos entornos**, así que la skill
  `consulta-boletines-oficiales` no puede leer el BOE desde aquí.
  Mientras no se añada el host en Ajustes, la vía que funciona es la que usó él
  el 9/12/2026: **descargar el PDF del BOE y adjuntarlo**. Se lee igual de bien
  y evita inventar normativa de memoria. La otra vía es pedírselo a la sesión
  con la extensión de Chrome, que sí llega: el 15/12/2026 contrastó así el
  BOE-A-2026-25973 y afinó dos matices de la publicación del día 18.
- **Hay otra sesión con la extensión de Chrome, y esta no la tiene.** Desde
  aquí no se llega ni a su ordenador ni a LinkedIn: `www.linkedin.com` no
  resuelve, y una URL `/feed/update/` pediría estar identificado, así que
  permitir el host tampoco serviría. Esa otra sesión sí edita los posts ya
  publicados, y **Typefully no se entera**: guarda lo que publicó, no lo que se
  ve ahora en LinkedIn. El 15/12/2026 su registro seguía diciendo 25 cuando el
  post vivo ya decía 30. Si lo publicado y lo que guarda Typefully no cuadran,
  **gana LinkedIn**, y desde aquí solo se comprueba si él lo mira o lo pega.
  Antes de dar por malo un post publicado, hay que preguntárselo.
- **Typefully no deja tocar nada de un borrador ya publicado.** Cualquier
  edición sobre un `published` se rechaza con `VALIDATION_ERROR`, ni siquiera
  una nota en el `scratchpad_text`. Y el **primer comentario solo se aplica en
  el momento de publicar**: sobre un post que ya existe no hay forma de
  ponerlo desde aquí. `create_comment` son comentarios internos sobre el
  borrador, que no salen a la red, y `create_engagement` programa otro
  borrador que **cita** al primero, que no es lo mismo que comentarlo.
- **La publicación del 15/12/2026 que guarda Typefully ya no existe.** Salió
  a las 9:30 con 25 acciones en vez de 30 y 400 horas, sin imagen y sin primer
  comentario, porque su borrador tenía `media_ids` vacío y `settings` a null.
  Él la borró y la volvió a publicar a mano ese día, con la cifra corregida,
  con la tarjeta `ig/9-credito-fundae.png` y con el comentario puesto. **La
  buena es `https://lnkd.in/p/e9umqAwc`**; el `urn:li:share:7538535853829144576`
  que sigue guardando Typefully apunta a una entrada borrada.
- Hay una rama `media-instagram` que aloja imágenes para Buffer. **No se mezcla
  jamás con `master`**: si llegara, esas imágenes se publicarían en la web.
- **Apps Script contra una API de Google no basta con declarar el permiso.** Se
  probó con Search Console el 2/12/2026: aun con `webmasters.readonly` en el
  `appsscript.json`, da 403 porque la API está apagada en el proyecto interno
  que Google asigna a cada script, y ese proyecto está oculto. Hizo falta crear
  un proyecto propio en Google Cloud **sin cuenta de facturación**, activar ahí
  la API, dejar la pantalla de permisos en modo prueba con su Gmail como único
  usuario, y vincularlo al script. Search Console no está entre los servicios
  integrados de Apps Script, así que por ahí no hay atajo. Si un 403 no se
  explica, hay que **imprimir la respuesta literal de Google**: fue lo que
  destapó el problema.
- **Lo que corre en la hoja «Search Console · frandocencia» no es el `.gs` que
  se escribió aquí.** Lo rehízo la extensión de Chrome y quedó mejor: pestañas
  `Resumen`, `Días`, `Consultas` y `Páginas`, ventana de 90 días y función
  programada `volcadoProgramado`. El código bueno está en el editor de Apps
  Script, no en el fichero del scratchpad.
- **El activador diario de esa hoja existe desde el 19/12/2026 y escribe solo**
  entre las 6:00 y las 7:00; el 20/12 lo hizo a las 06:26. Antes no existía: la
  hoja solo se había escrito el 2/12 dos veces y el 7/12 una, y las tres fueron
  a mano. **Cómo saber si sigue viva sin entrar en Apps Script:**
  `list_file_revisions` del conector de Drive sobre la hoja, y el campo
  «Actualizado» de la pestaña `Resumen`. Si no hay escritura de hoy ni de ayer,
  se ha parado. **Riesgo con fecha:** si la pantalla de consentimiento OAuth
  sigue en modo prueba, Google caduca la autorización a los siete días y la
  hoja se para en silencio, sin correo de aviso. Lo definitivo es publicar la
  aplicación en Google Cloud. **Desde aquí no se puede arreglar:** no hay
  conector de Apps Script y el de Drive devuelve `canEdit: false` en los
  ficheros de script. Tampoco se puede escribir a la extensión de Chrome: no
  es una sesión de Claude Code y no aparece en `ListAgents` ni en
  `list_sessions`. Se le pide a él.
  *(Cerrado el 1/01/2027: él confirmó que lo de Google Cloud y lo de Search
  Console ya lo hizo con la extensión de Chrome. **No se lo vuelvas a sacar
  como pendiente.** Si la hoja deja de escribirse, se comprueba con
  `list_file_revisions` y se le avisa, que es otra cosa.)*
- **Lo de los cuatro datos del CV del SCE está retirado.** Número de curso,
  código de especialidad, situación laboral y código postal: él dijo el
  1/01/2027 «olvídalo». No se le pide más.
- **Los correos a los centros que ya le contrataron los lleva Kai**, desde el
  1/01/2027. No es tarea de esta sesión y no se le ofrece.

## 9 · Al escribir

- Castellano, trato de tú, sin autobombo ni frases huecas.
- Cifras y códigos concretos antes que adjetivos. Un centro no necesita «amplia
  experiencia», necesita «250 horas certificadas por informe firmado del SCE».
- Poner el denominador cuando se dan horas parciales: «90 de las 420 del
  certificado». Blinda la afirmación y es su estilo.
- **Negrita en LinkedIn:** se usan los caracteres Unicode de sans-serif bold,
  pero **las vocales acentuadas y la ñ no tienen versión en negrita**. Una frase
  con tilde sale rota o, peor, mal escrita. Se eligen frases sin tildes, o se
  deja sin negrita. Generar los caracteres con un script, nunca a mano.
- **Instagram:** sin negrita Unicode. Mayúsculas y emoji, que se ven en todos
  los móviles y no rompen los lectores de pantalla.
