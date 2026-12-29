# Arreglos P1 de la web de CAPINI

**Fecha:** 28 de diciembre de 2026
**Estado:** publicados. Otra sesión subió el commit `e36ec1e` a GitHub a las 8:22 p. m.; las ocho páginas en línea son idénticas a las revisadas.
**Revisión independiente:** un segundo revisor probó los once arreglos por su cuenta y no encontró bloqueos. Aportó un pendiente menor en Oído.
**Origen:** hallazgos P1 de función rota de [AUDIT-WEB-CAPINI.md](AUDIT-WEB-CAPINI.md).

Los once arreglos están hechos. Cada prueba se ejecutó sobre la versión original (commit `eb7579b`) y sobre la corregida: el fallo aparece en la primera y no en la segunda.

## Qué cambió y cómo se comprobó

| ID | Archivo en `contenido_web/` | Cambio | Antes | Ahora |
|---|---|---|---|---|
| J1 | `musica-ninos/memoria-auditiva.html` | Se quitó el segundo registro de eventos del piano. | Con Re-Mi-Do, tocar Re una vez quitaba una vida. | Cuenta un toque, con ratón y táctil, también tras cambiar el ancho de pantalla. La melodía se completa. |
| J2 | `musica-ninos/index.html` | `openGame()` abre primero la pestaña Juegos. | Desde Inicio no se veía ningún juego. | Simón, Pares y Auditiva se abren y se ven. |
| J3 | `musica-ninos/index.html` | Lista propia para las 7 notas naturales. Los sostenidos toman su nombre de `NOTES`. | Do, Do#, Re, Re#…; números 1, 3, 5, 6, 1, 3, 5. | Do a Si, C a B y 1 a 7, en pistas y en las 21 teclas blancas. Oído también muestra los nombres correctos. |
| J4 | `musica-ninos/index.html` | Cada tecla suena con su octava. | Los tres Do sonaban a 130.81 Hz. Una tecla negra encendía tres. | Los Do suenan a 130.81, 261.63 y 523.25 Hz. Las 36 teclas dan su frecuencia y cada negra enciende solo la suya. |
| J5 | `aprendiendo-luk/index.html` | `finishGame()` lee el puntaje del juego activo y guarda cada partida una sola vez. | Memoria con 125 puntos guardaba 0. | Guarda 125 y se ve como mejor puntuación. Suma sigue igual (232 y 232). |
| J6 | `aprendiendo-luk/index.html` | Los temporizadores se inician una vez, usan el reloj real y se cancelan al terminar. | 3.9 a 6.2 s, con 21 a 40 sesiones guardadas. | 30.1 s y una sesión en Fácil, Medio y Difícil. El puntaje guardado coincide con los aciertos. |
| J7 | `presentacion-funciones-ejecutivas/index.html` y `-v2/index.html` | Se corrigió el cierre de paréntesis. | Error de sintaxis; el menú no se movía de la primera pestaña. | Sin errores. Las 6 pestañas se activan y el progreso llega a 100 %. |
| J8 | `puntos-ninos/registro.html` | La fecha usa la hora local, al registrar y en la gráfica. | El 28 a las 7 p. m. se guardaba como 29. | Correcto a las 5:59 p. m., 7 p. m., 11:59 p. m. del 31 de diciembre y 12:01 a. m. del 1 de enero. |
| J15 | `musica-ninos/index.html` | Oído acepta una respuesta por pregunta y solo después de que suena la nota. | Cinco clics subían de nivel con una pregunta. | Cinco clics cuentan como uno. Se sube al nivel 2 con cinco preguntas acertadas. |
| L1 | `sudoku-pizarra/index.html` | El enlace es `https://wa.me/?text=…`, sin número. | Iba a `wa.me/3411365236`. | WhatsApp deja elegir contacto. El texto conserva el resultado y el enlace al juego. |
| L2 | `index.html` | Se añadieron `apps`, `about` y `contact`, y una sección de contacto. | Los tres enlaces del pie no llevaban a nada. | Los tres llegan a su sección a 390 y 1280 px, sin desborde. |

## Decisiones que conviene revisar

- **WhatsApp del Sudoku:** se eligió dejar escoger contacto, porque el botón dice “Compartir”. Para mandarlo a CAPINI, el número sería `523411365236`.
- **Contacto del lobby:** WhatsApp, dirección, horario e Instagram se copiaron de páginas ya publicadas. No se añadió el correo.
- **“Sobre CAPINI”:** lleva a la sección existente “¿Por qué CAPINI?”.
- **Lecciones de piano:** siguen sonando en la primera octava, como antes.
- **Velocidad Visual:** la partida sigue contando aunque se cambie de pestaña del navegador, igual que Suma Rápida.

## Qué queda sin probar

- Safari, Firefox, celulares físicos y la app Android. Las pruebas usaron Chromium; la táctil fue simulada.
- El sonido de oído: se midieron las frecuencias que genera la página, no lo que sale por la bocina.
- El envío real por WhatsApp: se comprobó el enlace, no se abrió la aplicación.
- Los juegos de Música se cargan desde la dirección pública del sitio. En la prueba se sirvieron los archivos locales; dentro de Música, el arreglo J1 depende de la versión publicada.
- El uso de la página publicada: las pruebas se hicieron con los archivos locales.

## Pendiente encontrado en la revisión

**P2, Oído: los sonidos pendientes no se cancelan.** Ya ocurría antes de estos arreglos. Al pulsar “Nueva Nota” dos veces seguidas, las notas de la primera petición se mezclan con las de la segunda. Al salir de Oído siguen sonando las que faltaban: cinco notas en la prueba. Está en `playEarCadence()`, `playResolution()` y `showTab()` de `musica-ninos/index.html`. Arreglo propuesto: reunir todos los temporizadores de Oído y cancelarlos al pedir otra nota o salir.

## Qué no se tocó

- **C1**, el rango de edad de WPPSI-IV: lo debe confirmar la psicóloga.
- **Datos ya guardados:** los puntos registrados antes después de las 6 p. m. conservan la fecha del día siguiente. Las sesiones con 0 puntos siguen en el historial.
- **Hallazgos P2 en los mismos archivos:** Memoria Auditiva sigue saltando de la ronda 1 a la 3 (J10), los récords de Música no se guardan (J11) y los umbrales de estrellas no cambiaron (J9). Con ellos, Memoria en Fácil da una estrella incluso con el máximo de 125.
