# Auditoría web de CAPINI

**Fecha:** 28 de diciembre de 2026 · **Versión revisada:** commit `58d54bc` (`contenido_web/` sin cambios locales)
**Alcance:** lobby, `sudoku-pizarra/`, `aprendiendo-luk/`, `musica-ninos/`, `puntos-ninos/`, `presentacion-funciones-ejecutivas/` (y su `-v2`) y `lonas-iq/`.
**Modo:** solo lectura. Este archivo es el único cambio en el repositorio.

## Resumen

1. **Urgente: hay dos credenciales públicas en internet**, el token del bot de Telegram y una API key de MiniMax. Hay que revocarlas; borrar los archivos no basta.
2. **Varios juegos no funcionan como prometen.** Memoria Auditiva castiga respuestas correctas, dos de los tres juegos de AprendiendoLuk siempre guardan 0 puntos y los juegos de Música no abren desde Inicio.
3. **Compartir el Sudoku por WhatsApp usa un número sin código de país.**
4. **Puntos Niños no se sincroniza con Google Sheets.** Guarda solo en el navegador y cambia de día a las 6 p. m.
5. Los recursos y páginas enlazados cargan. Los enlaces rotos son tres anclas del pie del lobby; además, `/puntos-ninos/` da 404 si se abre sin `registro.html`.

| Prioridad | Significado | Hallazgos |
|---|---|---|
| P0 | Actuar hoy | S1, S2 |
| P1 | Función rota o dato incorrecto | J1–J8, L1, L2, C1 |
| P2 | Afecta a parte de los usuarios o a la confianza | S3–S5, J9–J13, L3, L4, A1–A7, R1–R4, M1–M4 |
| P3 | Mejora o limpieza | S6, L5, J14, P1–P5, M5 |

## 1. Seguridad y privacidad

Los valores secretos no se copian aquí. No se probó si siguen activos: deben tratarse como comprometidos.

| ID | Prior. | Hallazgo | Evidencia | Qué hacer |
|---|---|---|---|---|
| S1 | **P0** | Token de `@Capinibot` público. Si sigue activo, permite controlar el bot. | `TOOLS.md:52` y `MEMORY.md:40` en `HEAD`; el patrón también aparece en los dos archivos servidos por GitHub Pages. El repositorio es público. | Revocarlo en @BotFather y guardar el nuevo fuera del repositorio. |
| S2 | **P0** | API key de MiniMax escrita en el código. Si sigue activa, permite consumir la cuenta. | `contenido_web/aprendiendo-luk/minimax_test.js:10`, descargable desde el sitio. | Revocarla, revisar el consumo y usar `process.env`, como ya hace `generate_images_minimax.js:17`. |
| S3 | P2 | Se publican notas internas: `MEMORY.md`, `USER.md`, `TOOLS.md`, `AGENTS.md`. | Los cuatro responden 200 en GitHub Pages. | Sacarlas del repositorio público o publicar solo una carpeta del sitio. |
| S4 | P2 | Nombres de niños visibles: “Alexander, 6 años”, Luke, Dalia, Iris. | `musica-ninos/index.html` (encabezado); `puntos-ninos/registro.html:76-87`. | Confirmar si son reales; si lo son, usar alias o nombres configurables. |
| S5 | P2 | Chart.js se carga de un CDN sin verificación de integridad (`integrity`). | `puntos-ninos/registro.html:8` | Servirlo localmente o añadir `integrity` y `crossorigin`. |
| S6 | P3 | Hay respaldos y scripts de desarrollo publicados. | `musica-ninos/index.html.bak` (200 en vivo), `index.html.bak.v4-oscuro`, `aprendiendo-luk/generate_images_*.js` | Moverlos fuera del sitio. |

**Dos cuidados con S1 y S2:**

- Ambas claves entraron en el commit `ea52361` (29 de junio de 2026) y siguen en el historial. **Primero se revocan**; limpiar el historial es secundario.
- El token también está en la copia local de `AGENTS.md:137`, aún sin commit. Subir ese cambio lo publicaría otra vez. Borrar `TOOLS.md` localmente no lo retira de internet.

**Puntos Niños:** no hay claves, URL de Google ni código de sincronización. Al registrar puntos hubo cero peticiones de red; solo se escribió `puntos_kids_v4` en el navegador. **Música Niños:** no se encontraron credenciales.

## 2. Enlaces y rutas

| ID | Prior. | Hallazgo | Evidencia | Qué hacer |
|---|---|---|---|---|
| L1 | **P1** | “Compartir por WhatsApp” abre `wa.me/3411365236`, sin el 52 de México. Además, dirige el resultado a CAPINI en vez de dejar elegir contacto. | `sudoku-pizarra/index.html:2772`. El 200 de `wa.me` no prueba que el número sea válido. | Para elegir contacto: `https://wa.me/?text=…`. Para CAPINI: `523411365236`. |
| L2 | **P1** | “Apps Educativas”, “Sobre CAPINI” y “Contacto” no llevan a ningún lado. | `contenido_web/index.html:578,580,581`; no existen `#apps`, `#about` ni `#contact`. | Añadir esos `id` y una sección real de contacto. |
| L3 | P2 | `/contenido_web/puntos-ninos/` da 404. El lobby sí enlaza bien a `registro.html`. | 404 en vivo | Añadir un `index.html` que redirija. |
| L4 | P2 | Los enlaces del lobby y los juegos de Música usan la dirección completa de producción. Una copia local o la app abre la versión en línea y no funciona sin internet. | `contenido_web/index.html:418-509`; `musica-ninos/index.html:1124-1126` | Usar rutas relativas. |
| L5 | P3 | WhatsApp aparece como `521…` en Sudoku y `52…` en las guías. “Ver el brief” y “Copy para redes” abren Markdown sin formato. | `sudoku-pizarra/index.html:1397`; `lonas-iq/index.html:150-151` | Unificar en `52…`; ofrecer HTML o PDF. |

**Verificado en vivo (200):** las páginas enlazadas, el logo, los cuatro PDF de lonas y los dos documentos de `docs/`. También respondieron Bitrix24 Sites, Instagram, Telegram y jsDelivr, pero eso no confirma que las cuentas o el bot funcionen.

## 3. Errores de JavaScript y funcionamiento

La carga inicial solo da error de consola en las dos guías. Los demás fallos no muestran error y se encontraron usando las páginas.

| ID | Prior. | Hallazgo | Evidencia | Qué hacer |
|---|---|---|---|---|
| J1 | **P1** | **Memoria Auditiva cuenta doble cada tecla.** Con la melodía Re-Mi-Do, tocar Re una vez quitó una vida. | `memoria-auditiva.html:523` y `:555` registran los mismos eventos. | Quitar la llamada de la línea 555. |
| J2 | **P1** | **Los juegos no abren desde Inicio en Música.** El juego carga dentro de una sección oculta. | `openGame()`, `musica-ninos/index.html`; `#game-container` no visible tras pulsar Simón Dice. | Llamar a `showTab('juegos')` antes de abrir. |
| J3 | **P1** | **Las lecciones enseñan nombres equivocados.** Do-Re-Mi-Fa-Sol-La-Si aparece como Do, Do#, Re, Re#, Mi, Fa, Fa#. En modo numérico las teclas dicen 1, 3, 5, 6, 1, 3, 5. | `getName()` y `renderPiano()` mezclan índices de 7 y 12 notas. | Usar listas separadas para notas naturales y cromáticas. |
| J4 | **P1** | **Las tres octavas del piano suenan igual.** Los tres Do suenan a 131 Hz. | `playNote(note.name)` toma siempre la primera coincidencia. | Identificar la nota con su octava. |
| J5 | **P1** | **Memoria y Velocidad Visual siempre guardan 0.** Una partida de Memoria con 125 puntos terminó en 0. | `finishGame()` de AprendiendoLuk solo lee `suma.totalScore`. | Leer el puntaje del juego activo. |
| J6 | **P1** | **Velocidad Visual dura 7.5 s en vez de 30 s** y guardó 15 sesiones en una partida. | `renderVisualGame()` crea temporizadores nuevos en cada dibujo. | Iniciarlos una sola vez y cancelarlos al terminar. |
| J7 | **P1** | **La navegación animada de las guías no funciona.** Los enlaces saltan, pero no cambian la pestaña activa ni la barra de progreso. | `missing ) after argument list`: `presentacion-funciones-ejecutivas/index.html:252` y `-v2/index.html:255`. | Cerrar con `});}});});` en lugar de `});}}});`. Una copia corregida pasa la revisión de sintaxis. |
| J8 | **P1** | **Puntos Niños cambia de día a las 6 p. m.** El 28 de diciembre a las 7 p. m. registra el 29. | `registro.html:171` y `:237` usan hora UTC. | Construir la fecha con la hora local. |
| J9 | P2 | Las tres estrellas de Suma Rápida son inalcanzables: máximos 240, 450 y 720; se piden 400, 700 y 1000. | `finishGame()` | Ajustar los umbrales. |
| J10 | P2 | Memoria Auditiva salta de la ronda 1 a la 3. | `memoria-auditiva.html:713` y `:759` | Sumar una sola vez. |
| J11 | P2 | “Mejor” siempre muestra “—”: ningún juego guarda `simon_best`, `pares_best` ni `auditiva_best`. | `musica-ninos/index.html:1129` | Guardar el récord al terminar. |
| J12 | P2 | Quitar puntos ganados otro día también descuenta los de hoy. Con 100 hoy y 1000 en total, quitar 500 deja hoy en 0. | `registro.html:335-344` | Definir la regla y mostrarla. |
| J13 | P2 | Si falla el CDN, Gráficos da error. Si el dato guardado se daña, la página falla al iniciar. | `Chart is not defined`; error de `JSON.parse` | Manejar ambos casos con un aviso. |
| J14 | P3 | Las teclas negras están desplazadas 14 px, y 64 px en la octava 5. En Velocidad Visual el color delata la respuesta. Queda un marcador de conflicto de Git en el CSS. | `BLACK_KEYS`; `spawnVisualItems()`; `piano-acordes.html:478` | Corregir al tocar esos módulos. |

## 4. Accesibilidad

**Sudoku es la mejor base:** tiene etiquetas, avisos en vivo, celdas como botones y foco visible propio. No hay imágenes sin `alt` en ninguna página.

| ID | Prior. | Hallazgo | Evidencia | Qué hacer |
|---|---|---|---|---|
| A1 | P2 | Los pianos, Simón Dice, Memoria de Notas y varias tarjetas no se pueden usar con Tab y Enter. | Son `div` con clic. Medidos sin foco: 81 en Música, 111 en Acordes, 17 en Auditiva y 4 en Simón. Memoria de Notas crea 12 cartas así al empezar. El piano principal sí tiene atajos de letras. | Usar `<button>`. |
| A2 | P2 | Texto blanco sobre turquesa: contraste 2.44; sobre rosa: 2.23. El mínimo es 4.5, o 3 en texto grande. | Botones de Puntos, Sudoku y Lonas; pestañas de Música | Texto oscuro `#333333` sobre esos colores. |
| A3 | P2 | Texto turquesa `#4DB6AC` sobre blanco: 2.44. El turquesa oscuro `#00897B` queda cerca, con 4.32. | Puntos y guías; `#00897B` en Sudoku, Música y Lonas | Para texto pequeño, un tono más oscuro, como `#00796B`. |
| A4 | P2 | Los paneles del Sudoku no reciben ni retienen el foco. Con “Colores” abierto, pulsar 5 cambia el tablero. | Prueba de teclado. Escape sí cierra el panel. | Mover y retener el foco; ignorar atajos con un panel abierto. |
| A5 | P2 | Con las flechas se mueve la selección del Sudoku, pero el foco queda en otra celda. | Foco en la celda 0; selección en la 3 | Enfocar la celda elegida. |
| A6 | P2 | Pocos avisos para lectores de pantalla. Fuera de Sudoku no hay ningún `aria-*` ni `role`; el niño, los puntos y la pestaña activa solo se distinguen visualmente. | Recuento por página | Añadir `aria-pressed`, `aria-selected` y `aria-live`. |
| A7 | P2 | Las guías no tienen `h1`; solo Sudoku y las guías tienen `<main>`. Hay controles sin etiqueta: velocidad, impresión y marco de juegos. Ninguna página respeta “reducir movimiento”. | Revisión del DOM y CSS | Completar la estructura y añadir `prefers-reduced-motion`. |

El foco predeterminado del navegador es visible en los controles que se probaron, pero solo Sudoku define uno propio. El contraste sobre degradados no se midió de forma automática.

## 5. Diseño en celular y escritorio

Revisado a 390 × 844 y 1280 × 800. **Ninguna página produce desplazamiento horizontal.**

| ID | Prior. | Hallazgo | Evidencia | Qué hacer |
|---|---|---|---|---|
| R1 | P2 | En el lobby, Sudoku está dentro de la introducción: ocupa todo el ancho, queda pegado al texto y separado de las otras apps. | `contenido_web/index.html:400-423`; ambos tamaños | Mover la tarjeta a `.apps-grid`. |
| R2 | P2 | En la guía v2, “Contacto” se corta en el menú inferior (llega a 404 px de 390). En ambas guías, el encabezado de 74 px tapa el inicio de cada sección. | Captura a 390 px; la sección queda a 6 px del borde | Permitir ajuste del menú y añadir `scroll-margin-top`. |
| R3 | P2 | En Música, “Juegos” quedó fuera de la barra de pestañas, “Descargar App” se sale de su botón redondo y las tarjetas de juegos aparecen en todas las pestañas, duplicadas en Juegos. | Ambos tamaños | Corregir el cierre del contenedor, usar un botón rectangular y mover las tarjetas a Inicio. |
| R4 | P2 | En AprendiendoLuk, “Volver” tapa parte del encabezado y la portada sigue visible debajo del juego. | Capturas de juegos a 390 px | Reservar espacio y ocultar la portada al jugar. |

El piano de Acordes es más ancho que la pantalla, pero se desliza dentro de su contenedor y muestra una indicación.

## 6. Rendimiento

| ID | Prior. | Hallazgo | Medición | Qué hacer |
|---|---|---|---|---|
| P1 | P3 | Las cuatro imágenes de Lonas pesan 1.49 MB. | En WebP, calidad 85 y mismo tamaño: 0.19 MB (**−87 %**) | Convertirlas y revisar la nitidez. |
| P2 | P3 | El logo de 1280 × 1280 (179 KB) se muestra a 280, 58 y 46 px. En las guías, uno de 92 KB se ve a 46 px. | WebP de 560 px: 16 KB; de 120 px: 3–6 KB | Servir tamaños adecuados. |
| P3 | P3 | Las imágenes de Lonas no usan carga diferida ni declaran dimensiones. | `lonas-iq/index.html:138-193` | `loading="lazy"`, `width` y `height`. |
| P4 | P3 | Chart.js se descarga aunque no se abra Gráficos. | `registro.html:8` | Cargarlo al abrir esa pestaña. |
| P5 | P3 | Archivos sin enlace desde las páginas revisadas: `isotipo.png` y `wordmark.png` (en ambas guías) y el PDF `DUPLEX-LADO-CORTO` (1.2 MB). | Búsqueda de referencias en el HTML | Confirmar su uso antes de retirarlos. |

Los videos pesan 2.2 y 2.3 MB. El de la primera guía solo precarga metadatos y el de la v2 es una descarga, así que no frenan la carga inicial.

## 7. Marca y contenido

| Página | Logo | “Creciendo Juntos” | Tipografías | Colores |
|---|---|---|---|---|
| Lobby | Sí | Sí | Correctas | Correctos, sobre fondo azul oscuro |
| Sudoku | Sí | Sí | Correctas | Correctos |
| Lonas | Sí | Sí | Correctas | Correctos |
| Guía v1 | Sí | Sí | Correctas | Turquesa distinto: `#40B1B7` |
| Guía v2 | Sí | Sí | Correctas | Correctos; encabezado azul marino |
| AprendiendoLuk | **No** | **No** | Correctas | Correctos, sobre fondo azul oscuro |
| Música y Acordes | **No** | **No** | **Nunito no se carga; falta Montserrat** | Correctos, con acentos ajenos |
| Tres juegos de memoria | **No** | **No** | Cargadas | Correctos |
| Puntos Niños | **No** | **No** | Correctas | Correctos |

| ID | Prior. | Hallazgo | Evidencia | Qué hacer |
|---|---|---|---|---|
| C1 | **P1** | **Dato clínico por corregir:** las guías dicen WPPSI-IV “de 0 a 3 años”; la guía de marca dice 2 a 7. | v1 `:215`, v2 `:218`; `docs/BRAND_CAPINIMX.md` | Que la psicóloga confirme el texto. |
| M1 | P2 | El título del lobby dice “Centro de Atención y Prevención de Infancias”; el nombre oficial es “Centro de Atención Psicológica Integral y Neurodesarrollo Infantil”. | `contenido_web/index.html:6` | Usar el nombre oficial. |
| M2 | P2 | El lobby promete funciones no encontradas: grabación de melodías en Música; registro de usuarios y logros en Puntos. | Código de ambas apps | Ajustar el texto o crear las funciones. |
| M3 | P2 | Siete páginas no muestran logo ni lema. | Tabla anterior | Usar un encabezado común. |
| M4 | P2 | Las guías citan contenido adaptado de Upbility para “uso educativo no comercial”, pero también promueven servicios de CAPINI. | Pie de ambas guías | Confirmar el permiso con el titular. |
| M5 | P3 | “campana” en vez de “campaña”; “Psychology” en el título de Lonas; enlaces azul estándar en la guía v2. | `lonas-iq/index.html:6,118`; captura de v2 | Corregir. |

## Orden recomendado

1. **Hoy:** revocar las dos claves (S1, S2) y no subir `AGENTS.md` mientras contenga el token.
2. **Arreglos de pocas líneas:** J1, J2, J7, J8, J10, L1, L2 y el dato de WPPSI-IV (C1).
3. **Juegos:** J3–J6, J9 y J11.
4. **Privacidad y publicación:** S3, S4 y S6.
5. **Experiencia:** contraste, teclado, diseño en celular y marca.
6. **Rendimiento:** imágenes y logo.

## Cómo se revisó y qué falta

- Lectura del HTML y JavaScript, con más detalle en la lógica que en los estilos.
- Chromium con Playwright sobre un servidor en `127.0.0.1`: 13 rutas en dos tamaños, más pruebas de los fallos funcionales. No se usó ninguna credencial.
- Algunas pruebas llamaron directamente a funciones del juego para llegar antes al resultado.
- **No verificado:** Safari, Firefox, celulares físicos, lectores de pantalla, sonido real, la app Android, el contenido de los PDF y videos, el funcionamiento del bot, velocidad con red móvil y si las claves siguen activas.
- La búsqueda de claves usó patrones de Telegram, Google, GitHub, JWT y prefijos `sk-`; otro formato podría no aparecer.
