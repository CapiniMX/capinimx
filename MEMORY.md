# MEMORY.md — Conocimiento CAPINI

## 🏥 Marca CAPINI — datos clave (NO confundir con Cris)

**Cris NO es la fundadora.** Él es el socio tecnológico / TKO. La fundadora y dueña del centro es:

| Campo | Valor |
|-------|-------|
| **Fundadora** | **Psic. Ana María Vargas Hernández** |
| **Especialidad** | Neuropsicología Infantil, Estimulación Temprana, Evaluación & Diagnóstico Oportuno |
| **Cédula Prof.** | 13246850 |
| **WhatsApp** | 3411365236 (link: bit.ly/capinimx) |
| **Email** | capinimx@gmail.com |
| **Redes** | @CAPINImx (Facebook, Instagram, TikTok) |
| **Dirección** | Ricardo Flores Magón #7, Tamazula de Gordiano, Jalisco |
| **Maps** | maps.app.goo.gl/jX1iuJZHAZBomeNq6 |
| **Horario** | 9:00 AM – 6:00 PM |
| **Sitio actual** | capinimx.bitrix24.site |
| **Sitio en desarrollo** | capinimx.com |
| **Logo** | Dos manos abiertas sosteniendo cerebro rosa + "CAPINI Creciendo Juntos" |
| **Tagline** | Creciendo Juntos |
| **Significado** | **C**entro de **A**tención **P**sicológica **I**ntegral y **N**eurodesarrollo **I**nfantil |

**Catálogo de evaluaciones de Ana (estándar mundial):**
- TDAH, Autismo (TEA), Ansiedad, Depresión
- Coeficiente Intelectual: **WPPSI-IV** (2-7 años) · **WISC-V** (6-16) · **WAIS-IV** (adultos)
- Neuropsicológica Infantil: **ENI-P** (preescolares) · **ENI-2** (5-16)

Servicios generales: Terapia infantil/adolescentes, Terapia adultos, Estimulación temprana, Talleres, Circuitos sensoriales.

**Inversión pendiente:** ~$20,000 MXN en equipo (mesitas para talleres, etc.). El servicio más lucrativo para recuperar es **Evaluación IQ** (escalas Wechsler).

## Cuentas y accesos

| Recurso | Credencial / URL |
|---------|------------------|
| GitHub repo | https://github.com/CapiniMX/capinimx |
| GitHub user (Cris) | `piztian` (token en keyring) |
| GitHub Pages | https://capinimx.github.io/capinimx/ |
| Bot Telegram `@Capinibot` | Token en el llavero del sistema (no en el repo) |
| MiniMax API (Capini) | API key separada en `~/.openclaw/openclaw.json` como `MINIMAX_API_KEY_CAP` |
| Sesión OpenClaw `cap` | workspace = `~/clawd/repos/capinimx/` |

## URLs públicas activas

- **Lobby principal:** https://capinimx.github.io/capinimx/
- **AprendiendoLuk:** https://capinimx.github.io/capinimx/contenido_web/aprendiendo-luk/
- **Piano + chords + ear trainer:** https://capinimx.github.io/capinimx/contenido_web/musica-ninos/piano-acordes.html
- **Link corto piano:** https://tinyurl.com/2ymkbm6p
- **Galería de lonas:** https://capinimx.github.io/capinimx/contenido_web/lonas-iq/ <!-- project: github.com/CapiniMX/capinimx -->
- **Sudoku Pizarra:** https://capinimx.github.io/capinimx/contenido_web/sudoku-pizarra/ <!-- project: github.com/CapiniMX/capinimx -->
- **Guia Funciones Ejecutivas:** https://capinimx.github.io/capinimx/contenido_web/presentacion-funciones-ejecutivas/ <!-- project: github.com/CapiniMX/capinimx -->

## Estructura del repo

```
capinimx/
├── android/                    ← Capacitor (NO build sin pedir)
├── contenido_web/
│   ├── aprendiendo-luk/        ← 3 mini-juegos
│   ├── musica-ninos/           ← Piano 5 oct + chords + ear trainer
│   ├── puntos-ninos/           ← Registro con estrellas
│   ├── assets/                 ← Imágenes, iconos
│   └── index.html              ← Lobby principal (v3.0)
├── docs/                       ← Investigaciones (octavas, ear trainer)
├── node_modules/               ← Capacitor
├── package.json                ← @capacitor/android
└── .gitignore                  ← DS_Store, logs, node_modules
```

## Bot de Telegram (Capinibot) <!-- project: github.com/CapiniMX/capinimx -->

- Script: `~/clawd/bots/capinibot.py` — Token en el propio archivo
- **Servicio persistente (launchd):** `~/Library/LaunchAgents/com.capini.capinibot.plist`
  (KeepAlive + RunAtLoad). Logs: `~/clawd/logs/capinibot.out.log` / `.err.log`
  Reiniciar: `launchctl kickstart -k gui/$(id -u)/com.capini.capinibot`
  Python: `~/clawd/venv/bin/python3` (PTB 22.6)
- **Owner chat ID (Cris):** 862965710 — ahí se reenvían los resultados que los niños comparten
- Comandos: `/start` `/musica` `/sudoku` `/web` `/descargar` `/info` `/noticias`
- **Sudoku Pizarra integrada:** comando `/sudoku` + botón de menú. El bot detecta el
  resultado compartido (deep link `t.me/Capinibot?text=`) y lo reenvía a Cris.
- **Trampa conocida:** el texto del usuario se escapa con `html.escape()` y se manda con
  `parse_mode="HTML"`. Crudo con Markdown, un `_` o `*` del niño rompe el send (HTTP 400).

## Sudoku Pizarra (web app) <!-- project: github.com/CapiniMX/capinimx -->

- Ruta: `contenido_web/sudoku-pizarra/index.html` (un solo archivo, vanilla, sin build)
- **3 temas de color** vía `data-tema` en `<html>`: **claro** (default), **medio** (crema cálido), **oscuro** (azul noche)
  - Persistidos en localStorage `capini-sudoku-tema`; aplicados en `<head>` para evitar parpadeo
  - El CSS usa variables semánticas (`--superficie`, `--tablero`, `--tablero-alt`, `--tablero-vecina`,
    `--tablero-mismo`, `--tablero-sel`, `--texto-suave`, `--borde-tenue`, `--borde-fuerte`, `--acento`,
    `--acento-osc`, `--on-acento`, `--error-fondo`, `--error-texto`, `--overlay-fondo`)
  - En oscuro: turquesa de usuario `#7FD8CF` y error `#FF8FAB` (legibles sobre fondo oscuro)
- Partida guardada en localStorage `capini-sudoku-pizarra-v1` (tablero, notas, solución, segundos, dificultad, pistas)
- **Compartir por Telegram** → `t.me/share/url?url=<juego>&text=<resultado>`;
  **Enviar a @Capinibot** → `t.me/Capinibot?text=<resultado>` (el bot reenvía a Cris)
- Compartir por WhatsApp: `wa.me/3411365236?text=<resultado>`
- **Panel de configuración de colores** (botón "Colores" en el header): 15 selectores
  - Fondo de página (superior/inferior, `--fondo-1`/`--fondo-2`), tablero (fondo, alternas,
    resaltadas, mismo número, seleccionada), líneas y bloques 3×3, números (usuario/fijo),
    notas, texto, acentos y color de error
  - Vista previa en vivo, hex visible, botones **Aplicar** y **Restablecer**
  - Persistido en localStorage `capini-sudoku-colores`; los personalizados sobreviven al
    cambio de tema, el resto sigue al tema activo
- **La imagen del tablero compartido (canvas 1080×1080) usa los colores personalizados**:
  lee todo del CSS vivo, sin valores hardcodeados del tema
  - Screenshot: `docs/screenshots/sudoku-imagen-personalizada.png`
  - El tablero en pantalla muestra damero (`.celda--par` sí se aplica, 40 de 81 celdas)
  - `.celda--vecina` usa `--tablero-vecina` (antes usaba `--rosa-tenue`, control inerte)
- Screenshots: `docs/screenshots/tema-{claro,medio,oscuro}.png`,
  `sudoku-panel-colores.png`, `sudoku-colores-personalizados.png`, `sudoku-tablero-compartido.png`,
  `sudoku-imagen-personalizada.png`, `sudoku-movil-oscuro.png`, `sudoku-desktop-oscuro.png`

## Productos y nombres

- **CAPINI** = marca del centro psicológico de Ana (Centro de Atención **Psicológica** Integral y Neurodesarrollo Infantil)
- **AprendiendoLuk** = mini-juegos entrenamiento mental
- **La Aventura Musical de Alexander** = piano + chords + ear trainer
- **Puntos Niños** = registro con estrellas

## 📜 Campaña de lonas (4 diseños 3m×1m)

| # | Lona | Objetivo | Estado |
|---|------|----------|--------|
| 1 | Evaluaciones para adultos | Romper percepción "solo niños" | Brief listo |
| 2 | **IQ (WISC/WAIS/WPPSI)** | Servicio estrella, ROI alto | Brief + prompt Claude Design listos |
| 3 | Talleres vacaciones verano 2026 | Llenar talleres julio 2026 | Pendiente: temas, precios, edades |
| 4 | Directorio de servicios (pared) | Menú permanente de servicios | Brief + prompt listos |

**Specs comunes:** 3m × 1m, horizontal, lona vinílica exteriores, ≥150 DPI real, legible a 5-10m.
**Docs completos:** `docs/BRIEF_LONAS.md` · `docs/BRAND_CAPINIMX.md` · `docs/PROMPTS_CLAUDE_DESIGN.md`
**Brief de IQ (vigente):** `docs/BRIEF-LONA-IQ.md` (22-dic-2026)

### Galería de lonas (web)
- Ruta: `contenido_web/lonas-iq/index.html` — vanilla, sin build, 4 piezas en preview
- Imágenes: `lona-3x1.png`, `tarjeta-{turquesa,rosa,degradado}.png` (optimizadas ≤1600px)
- Enlace en el **pie del lobby** como "Materiales impresos" (no es una app infantil)
- Link al PDF de imprenta: `../../assets/banners/iq/Lona-IQ-3x1.pdf` (sí lo sirve Pages)
- **GitHub Pages tarda ~2 min en redesplegar** tras el push: si da 404, revisar
  `gh run list` antes de asumir que está roto

### Lona IQ — datos duros medidos
- ✅ **Lona 3×1 m ARMADA**: `assets/banners/iq/Lona-IQ-3x1.html`
  - PDF de imprenta: `assets/banners/iq/Lona-IQ-3x1.pdf` (MediaBox 3000×1000 mm exactos)
  - PNG 150 DPI: 18000×6000 px = 152.4 DPI (fuera del repo: `~/clawd/banners-salida/`)
  - Logo **vectorizado**: `assets/logo/capini-icono.svg` (generado con potrace, ver `docs/vectorize-logo.py`)
  - Wordmark "CAPINI"+"Creciendo Juntos" compuesto **en texto** (el oficial es raster con textura distress)
  - QR local HD: `assets/wa-links/wa-link-uxx5er-hi.png` (2400×2400, error_correction=H)
  - Verificado: QR decodifica desde la captura, logo sigue vectorial en el PDF, 0 errores
- ⚠️ **Trampas de potrace**: `-b` es el flag de backend; potrace espera NEGRO=figura;
  su `<g transform>` (translate+scale con Y volteada) es OBLIGATORIO
- `assets/banners/iq/` tenía **tarjeta 30×10 cm** (`@page 300mm 100mm`), NO la lona 3×1 m
- **150 DPI sobre 3000 mm = 17 717 px de ancho ⇒ `deviceScaleFactor` ≈ 7.5**
  (`capture-banners.js` usa 2 ⇒ las capturas actuales quedan en **40 DPI**, 27% del mínimo)
- Neutralizar el auto-escalado antes de capturar: `#banner{transform:none !important}`
- PDF a la imprenta: `preferCSSPageSize:true` y **sin** `width`/`height`
- **Problemas detectados en los 3 banners IQ:**
  - El **logo NO carga** en ninguna variante (`capini_logo_compact.png` / `_t.png` / `.png` no existen) → `naturalWidth: 0`
  - El **QR se baja de `api.qrserver.com`** al renderizar (se cae sin internet)
  - Logo de origen 500×500 **no alcanza** para lona de 3 m (33.9 DPI al escalarlo)
  - Falta dirección completa y horario en el bloque `.loc`
- Logo bueno: `assets/logo/capini-logo-transparent.png` (500×500) · QR local: `assets/wa-links/wa-link-uxx5er.png` (300×300)
- QR del IQ verificado → `wa.link/uxx5er` → WhatsApp `5213411365236` con texto "Me interesa saber el IQ de mi hijo/hija!"
- **Pendiente con Ana:** precio de la evaluación de IQ (define el ROI vs $20k), formato primero, puntos del pueblo, logo en alta resolución

## Audiencias

- **Niños 4-12 años** (target principal)
- **Padres/madres** que compran la app o la descargan
- **Terapistas/educadores** que la usan en sesiones

## Paleta y tipografía (intocable)

```css
:root {
  --turquesa:    #4DB6AC;  /* primario */
  --rosa:        #F48FB1;  /* secundario */
  --negro:       #333333;
  --blanco:      #FFFFFF;
  --rosa-piel:   #FDDCCC;
  --turquesa-claro: #B2DFDB;
  --gris-claro:  #F5F5F5;
}
/* Fonts: Montserrat (headings) + Nunito (body) */
```

## Método Functional Ear Trainer (Alain Benbassat)

**Estado:** parcialmente implementado en v3.5/v3.6.

**Lo que YA existe:**
- Pestaña "🎧 Oído" con 3 niveles progresivos
- Cadencia I-IV-V-I antes de cada nota (establece tónica)
- Reference melody (3-4 notas del nivel antes de la nota a adivinar)
- Opciones de botones con colores por nota
- Level up automático después de 5 aciertos
- Muestra nota correcta con color al fallar

**Lo que FALTA:**
- **Resolución melódica** — después de adivinar (correcto o incorrecto), tocar melodía que resuelve la nota a la tónica
  - Ej: si nota era Mi → resolver Mi-Re-Do
  - Ej: si nota era Fa → resolver Fa-Mi-Re-Do

**Documento completo:** `docs/investigacion-functional-ear-trainer.md`

## Piano — Estado actual (v3.6)

- **Rango:** 5 octavas (C2-C6) — 60 notas totales
- **Ancho:** min-width 2100px (scroll horizontal en móvil)
- **Teclas blancas:** 28 (WhiteIdx 0-27)
- **Teclas negras:** 20 (5 octavas × 4)
- **Último fix:** commit `83e6c59` rebuild piano keys via JS for pixel-perfect

## claude-mem (memoria persistente entre sesiones)

- Extension de OpenClaw en `~/.openclaw/extensions/claude-mem` (kind: `memory`).
  Es el **memory slot** del gateway: graba observaciones de cada sesion y las
  inyecta al prompt siguiente via el hook `before_prompt_build`.
- **Worker**: puerto 37701 - Web UI: http://127.0.0.1:37701 - DB: `~/.claude-mem/claude-mem.db`
- **Parche propio (importante):** `docs/claude-mem-patch.py` y doc en `docs/claude-mem.md`
  Sin el parche NO funciona para OpenClaw: el worker deriva el proyecto del cwd del
  GATEWAY (`~/.openclaw`) y todas las sesiones caen en el bucket `.openclaw`,
  pero el plugin pide `openclaw` + `openclaw-<agentId>`, que no existen.
  La inyeccion nunca encontraba nada y el agente NO recibia contexto entre sesiones.
  El parche manda el cwd real del workspace en `/api/sessions/init`; con cwd presente
  el worker respeta el nombre enviado y cada agente queda en su bucket:
  `openclaw-cap`, `openclaw-main`, `openclaw-bitrix24`...
  **Se pierde si claude-mem se actualiza**: reaplicar con `python3 docs/claude-mem-patch.py` (hace el reload solo).
- **Consultas desde OpenClaw** (el worker NO expone MCP, `/v1/mcp` no existe):
  - timeline: `GET /api/context/inject?projects=openclaw,openclaw-cap`
  - busqueda: `GET /api/search?query=<texto>&project=openclaw-cap`
  - proyectos: `GET /api/projects`
- Historial migrado: las 31 observaciones de CAPINI que estaban en `.openclaw` se movieron a
  `openclaw-cap` (backup de DB: `~/.claude-mem/claude-mem.db.bak-migracion`).
- `MEMORY.md` sigue siendo la fuente de verdad del repo (versionada en git);
  claude-mem es la capa de captura automatica entre sesiones.
## Auditoria web con OpenRig (28/dic/2026)

- Reporte completo: `docs/AUDIT-WEB-CAPINI.md` (equipo starter: builder Claude Code + reviewer Codex, solo lectura)
- **P0 ya corregidos** (commit `6edb528`):
  - API key de MiniMax hardcodeada en `contenido_web/aprendiendo-luk/minimax_test.js`, descargable desde el sitio. Ahora usa process.env
  - Token del bot de Telegram en TOOLS.md y MEMORY.md (servidos por Pages). Sustituido por referencia al llavero
  - Dejan de servirse scripts de desarrollo y .bak (gitignore)
  - **Pendiente del usuario: revocar ambas claves y limpiar el historial de git**
- **P1 de funcion rota (sin arreglar):**
  - J1 Memoria Auditiva cuenta doble cada tecla; J2 los juegos no abren desde Inicio en Musica;
    J3 las lecciones enseñan nombres de nota equivocados; J4 las 3 octavas del piano suenan igual;
    J5 Memoria y Velocidad Visual siempre guardan 0 puntos; J6 Velocidad Visual dura 7.5 s en vez de 30;
    J7 error de sintaxis en las dos guias (navegacion rota); J8 Puntos Niños cambia de dia a las 6 p. m. (UTC);
    L1 compartir por WhatsApp sin codigo de pais; L2 tres anclas del pie del lobby no existen; C1 WPPSI-IV dice 0-3 anios
- **P2 principales:** contraste bajo (blanco sobre turquesa 2.44), teclado inaccesible en pianos y tarjetas,
  nombres de ninos visibles en el sitio, notas internas de CAPINI publicadas, Chart.js sin integrity.

- **P1 ya corregidos** (commit `e36ec1e`, verificados por builder y reviewer):
  - J1 Memoria Auditiva no cuenta doble; J2 los juegos abren desde Inicio; J3 nombres de nota correctos;
    J4 cada tecla suena con su octava; J5 se guarda el puntaje real; J6 Velocidad Visual dura 30 s;
    J7 error de sintaxis corregido en las dos guias; J8 Puntos Niños usa hora local;
    J15 Oido acepta una respuesta por pregunta; L1 WhatsApp deja elegir contacto; L2 anclas del pie existen
  - Detalle y pruebas: `docs/ARREGLOS-P1.md`
  - C1 (rango de edad de WPPSI-IV) sigue PENDIENTE de la psicologa
- **P2 que el builder dejo sin tocar:** J10 Memoria Auditiva salta de ronda 1 a 3, J11 los records de Musica no se guardan, J9 los umbrales de estrellas no se ajustaron

## Auditoria web P2 (29 de 31 hallazgos) - 29-dic-2026

Commits `a3e06ad` (P2) y `1a6c4b0` (link relativo del Sudoku). 13 paginas en 200,
0 errores de consola a 390x844 y 1280x900, sin scroll horizontal.

- **S3 resuelto y VERIFICADO en produccion**: `_config.yml` en la raiz con `exclude:` de
  Jekyll. MEMORY.md, USER.md, AGENTS.md, SOUL.md, package*.json y las notas internas de
  docs/ ahora dan **404**; assets/, contenido_web/, index.html, docs/BRIEF-LONA-IQ.md y
  docs/COPY-LONA-IQ-REDES.md siguen en 200.
  **TRAMPA**: las reglas de exclude son globs de `File.fnmatch` (coincidencia completa).
  `docs/AUDIT-` NO excluye nada; `docs/AUDIT-*` si. Validar con ruby antes de confiar.
  NO agregar `.nojekyll` (desactivaria el exclude).
- **S4**: los ninos de Puntos Kids salen de una constante editable y se guardan en
  localStorage (`capini-puntos-ninos`); el sitio ya no expone nombres reales.
- **S5**: Chart.js se sirve local en `assets/vendor/chart.umd.min.js` (sin CDN).
- **L3**: `contenido_web/puntos-ninos/index.html` redirige a registro.html.
- **L4**: lobby y Musica con rutas relativas. En el Sudoku quedan 2 URLs absolutas a
  proposito (texto de WhatsApp/Telegram y el dibujado en la imagen del tablero).
- **J9**: umbrales de estrellas proporcionales al maximo real (antes 3 estrellas eran
  imposibles: pedian 400/700/1000 con maximos de 240/450/720).
- **J12**: "Quitar puntos" sale de los dias anteriores (del mas reciente al mas antiguo);
  hoy solo se toca si no alcanza. Medido: total 1000 -> 600 con hoy intacto en 100.
- **J13**: Chart.js ausente y localStorage corrupto ya no rompen la pagina.
- **A1**: 111 botones reales en el piano (0 divs con onclick), con aria-label por nota.
- **A4/A5**: en Sudoku el foco entra al panel y se retiene (el atajo 5 se ignora con el
  panel abierto y funciona con el cerrado); el foco sigue a la celda seleccionada.
- **A2/A3**: `#333333` sobre turquesa/rosa (5.18/5.66) y `#00796B` sobre blanco (5.32).
  `--turquesa` y `--rosa` NO se tocaron.
- **A7**: h1 + main + prefers-reduced-motion en las 13 paginas.
- **R1-R4, M1-M5**: Sudoku al grid del lobby, menu de la guia v2 completo a 390px,
  "Juegos" dentro de la tablist, Volver sin solape, nombre oficial, sin promesas falsas,
  encabezado comun con logo y lema en las 13, titulo de Lonas en espanol.
- **PENDIENTE con la psicologa**: C1 (rango de edad de WPPSI-IV) y el permiso de uso
  de Upbility (M4). M4 solo se separo en el texto; el permiso sigue sin confirmar.

### Trampas del flujo con Claude Code en paralelo
- `claude -p` con el prompt en el argumento rompe si el texto empieza con `--`:
  pasarlo por stdin (`< /tmp/brief.md`).
- Detached con `&` y `setsid` NO sobrevive; usar `tmux new-session -d`.
- Tres de los cuatro trabajadores chocaron con el limite de uso de Claude
  (`resets 5:10pm`). Conviene trabajo pequeno y briefs por archivo con scope exclusivo.
- Verificar el trabajo de un subagente con TUS propias pruebas, no con su reporte.

## Bot de Telegram: token rotado y credenciales fuera del codigo (30-dic-2026)

**El bot estaba MUERTO** y nadie lo noto: el token de Telegram fue revocado (401) y el
servicio de launchd seguia activo pero cada intento fallaba con InvalidToken.
El proceso no muere, solo falla: hay que mirar el log, no el estado del servicio.

- **Token nuevo aplicado** (30-dic 09:03). Servicio com.capini.capinibot con un solo
  proceso, getMe 200, deleteWebhook 200 y getUpdates 200 en bucle. Sigue siendo admin
  del canal @PsicologiaMx (id -1001333840998) y puede publicar.
- **Credenciales FUERA del .py**: capinibot.py ya no tiene ni un literal. Las lee de
  ~/clawd/bots/.capinibot.env (permisos 600), que esta en el .gitignore.
  **El archivo local manda sobre el entorno**: si el shell exporta otra key, el bot usa
  la suya. (Con setdefault ganaba la del shell y el bot usaba la de CeluCenter.)
- **Scripts de apoyo** (en ~/clawd/scripts/):
  - revivir-capinibot.sh <TOKEN> valida el token contra la API, lo guarda y reinicia.
  - purgar-historial-capini.sh [--force-push] quita del historial las dos
    credenciales que estuvieron publicadas. Probado en un clon: se van las dos, quedan
    los 191 commits y HEAD identico.
- **LOG del bot**: ~/clawd/bots/logs/capinibot.log, NO ~/clawd/logs/capinibot.log
  (ahi solo estan el out/err de launchd).
- **409 Conflict** = hay dos instancias del bot. Matar la otra antes de arrancar.
- **PENDIENTE con Cris**: revocar la API key de MiniMax que si sigue viva (la del
  commit ea52361, prefijo sk-cp-n-); se borra en platform.minimax.io.
  Y decidir si purgamos el historial (force push al repo publico). RESUELTO: la purga se hizo el 30-dic y la key resulto NO ser valida (estaba
  partida por un espacio en el archivo). No hay nada que revocar.

## Historial de git purgado (30-dic-2026, 10:52)

El repo publico de CAPINI ya no tiene credenciales en su historia. Se reescribieron
todos los commits con git-filter-repo: el contenido del sitio quedo IDENTICO (mismo
shasum en los archivos clave) y los 148 commits de main se conservaron.

- **Force push**: ff245e2 -> a9f501a. main local quedo atrasado y hubo que
  sincronizarlo antes (git branch -f main feature/p2-accesibilidad), porque el
  push por defecto (origin main) habria borrado los commits recientes.
- **git-filter-repo quita el remote origin** cuando el clon viene de un path local.
  Hay que restaurarlo: git remote add origin https://github.com/CapiniMX/capinimx.git
- **Los hashes viejos ya no existen.** Para referencias estables usar el mensaje
  del commit, no el hash.
- **Copia de seguridad**: ~/clawd/repos/capinimx.git.bak-20261230-104850 (git-dir
  completo, con la historia vieja). Borrarla cuando ya no haga falta.
- **Verificacion**: clon fresco de GitHub -> 0 credenciales (ni sk- ni tokens de
  Telegram), y los marcadores CLAVE_RETIRADA / TOKEN_RETIRADO en su lugar.
- **Lo que la purga NO hace**: no invalida la credencial. La API key de MiniMax
  sigue viva y hay que borrarla en platform.minimax.io.
- **Los clones viejos** que alguien tenga siguen conteniendo las credenciales.
  Por eso la revocacion es obligatoria, no opcional.

## Bot de Telegram: IA arreglada (01-ene-2027)

El bot estaba muerto por DOS cosas a la vez: el token de Telegram revocado (401) y la
llamada a MiniMax rota. Las dos ya estan arregladas.

- **MiniMax: el endpoint estaba mal.** El bot usaba
  /v1/text/chatcompletion_v2 con el modelo MiniMax-Text-01, que ya no existe
  (2069). El provider minimax-cap del gateway usa la API compatible con Anthropic:
  https://api.minimax.io/anthropic/v1/messages con cabeceras x-api-key y
  anthropic-version 2023-06-01, y la respuesta viene en content[].text (puede
  venir antes un bloque thinking, que se descarta).
- **El modelo ahora es configurable**: MINIMAX_MODEL en .capinibot.env
  (MiniMax-M3.1-Flash funciona; MiniMax-M4 responde 0 pero no genera resumen).
- **max_tokens 2000**: con 500 el modelo gastaba el presupuesto en el bloque de
  razonamiento y el resumen salia cortado (144 chars). Con 2000 salen ~925 chars.
- **Los errores ahora se ven**: MiniMax responde HTTP 200 incluso cuando rechaza la
  peticion; el error real viene en base_resp.status_code (1004 login fail, 2049
  invalid api key, 2069 modelo no disponible). El bot comprueba ese codigo y lo
  deja en el log. Leer solo el status HTTP da falsos positivos.
- **Verificado de punta a punta**: generar_resumen_ia con un articulo real de
  autismodiario.com devuelve un resumen de 925 chars en espanol. TTS de ElevenLabs
  devuelve audio real (18 KB mp3).
- **El repo de CeluCenter no versiona bots/**: todo el bot vive solo en disco local,
  asi que no hay commit que hacer ahi.

## Bot de Telegram: funciones nuevas (02-ene-2027)

El bot paso de "reparte links" a "orienta a los padres". Comandos actuales:
`/start /help /juegos /musica /sudoku /web /descargar /info /pregunta
/servicios /suscribir /cancelar /noticias`

- **`/pregunta` — IA para padres.** Usa MiniMax con el contexto real de CAPINI
  (servicios, WPPSI/WISC/WAIS/ENI, telefono, direccion, horario). Prohibido
  diagnosticar: responde como orientacion y cierra con WhatsApp.
- **Lead a Ana.** Si la pregunta huele a evaluacion (`CLAVES_EVALUACION`), el bot
  ofrece el boton "Mandar mi pregunta a Ana" (`callback_lead`) y la pregunta
  llega al chat del owner con nombre y Telegram ID.
- **`/servicios`** — catalogo de evaluaciones y datos de contacto.
- **`/juegos`** — todas las apps con botones directos.
- **Digest diario 8:30.** Job interno (`_job_diario`) + `/suscribir`/`/cancelar`.
  Envia resumen IA de las noticias + reto de Sudoku. Estado en
  `suscriptores.json` y `estado_diario.json` (junto al bot, fuera de git).
- **Candado en `/noticias`.** Antes cualquier padre podia publicar en
  @PsicologiaMx. Ahora solo el owner publica; los demas ven solo titulares.
- **Filtros de texto de la IA** (`_limpiar_ia` + `_ia_a_html`): quitan
  ideogramas chinos, tags HTML crudos (`<link>`) y pipes sueltos; el resultado
  se manda en modo HTML, no Markdown legacy (el `**bold**` del modelo rompia el
  envio).
- **RSS con User-Agent.** Sin cabecera, autismodiario y redcenit devolvian 403.
- **Menu corregido:** el bot decia "3 octavas" y "Juegos Mentales - Pronto"
  cuando ya habia 5 lecciones, 3 juegos vivos y 5 apps.
- **Nota:** el codigo del bot vive en `~/clawd/bots/`, que NO se versiona en el
  repo de CeluCenter. Los cambios no requieren commit.

## Bot: como se usa la IA (02-ene-2027, segunda vuelta)

Cris probo /pregunta y escribio "ok". El bot lo mando a la IA y contesto
un saludo generico ("¿En que te puedo ayudar regarding CAPINI?"). Tres
fallos reales y como quedaron:

- **El padre escribe su duda libre, sin comando.** "/pregunta" es
  opcional: cualquier texto que parece pregunta la contesta la IA
  (`_parece_pregunta`). Menu con "Escribe tu pregunta tal cual".
- **"ok" / "hola" ya no gastan IA.** `_parece_pregunta` distingue una
  consulta real de un saludo o acuse (`SALUDOS_Y_ACKS`). Antes cada "ok"
  era una llamada a la API y una respuesta inutil.
- **El modelo mezcla idiomas.** MiniMax mete palabras en ingles y a veces
  filtra su bloque de razonamiento. Se corrigio con:
  - `MINIMAX_MODEL=MiniMax-M2.7` (M2.7 sale mas limpio que M3.1-Flash)
  - `_limpiar_ia` quita ideogramas, tags HTML y pipes sueltos
  - `_tiene_ingles` detecta ingles por palabra exacta, raiz y sufijo
    (-ing, -ness). OJO: -tion/-sion/-ous se EXCLUYEN porque colisionan
    con español (tension, extension)
  - `_reparar_ia` manda la respuesta sucia al modelo para que la corrija
  - Si aun queda ingles, se traduce lo traducible y se manda igual: una
    respuesta casi buena le sirve mas al padre que un "no pude responder"
  - `_calidad_bloqueante` solo descarta lo inutilizable (vacia, corta,
    ideogramas, razonamiento filtrado, palabras partidas con barra)
- **Medicion:** con 5 preguntas reales quedaron 3 limpias, 2 con 1 palabra
  en ingles y 0 respaldos. Antes: 3 de 5 caian al respaldo.
- La IA responde en modo **HTML** (`_ia_a_html`), no Markdown legacy: el
  `**bold**` del modelo rompia el envio.

## Bot: consultas de padres, a quien le llegan (02-ene-2027)

Cris: "esta bien que me llegue, para poder contestar porque Ana no revisa
el telegram tanto". Y luego: "que tambien le llegue a Ana".

- **El lead va a Cris y a Ana.** Los destinos son chat ids o @usernames.
  - `LEAD_CHAT_IDS` en `.capinibot.env` (coma separados), y/o
  - `/activar` — el usuario se registra solo en `destinos_leads.json`.
    Ana lo manda una vez y ya recibe las consultas.
  - Cris (OWNER_CHAT_ID) es destino SIEMPRE: un `/activar` de otra
    persona no lo deja fuera.
- **Bug corregido: la consulta llegaba sin la pregunta.** La pregunta vivia
  en `ctx.user_data`, que se pierde al reiniciar el bot. Ahora se guarda
  en `consultas.json` (id, fecha, nombre, telegram_id, chat_id, pregunta,
  estado) y el boton solo lleva el id (`lead:<id>`).
- **El boton ya no borra la respuesta de la IA**: se avisa con un toast
  (`query.answer`) y se manda un mensaje nuevo al padre.
- **`/responder <chat_id> <texto>`** — el equipo contesta al padre desde
  Telegram. Solo lo pueden usar los chats destino (control de acceso:
  un padre no debe poder mandar mensajes a otros chats).
- **`/consultas`** — lista las pendientes con su `/responder` listo.
- **Registro en disco:** `consultas.json` guarda las ultimas 200 con
  estado `pendiente`/`respondida`, por si a alguien se le pierde el
  mensaje de Telegram.

## Bot: Ana ya recibe las consultas (02-ene-2027)

- **Ana (Psic. Ana María Vargas Hernández)**: Telegram chat ID `906735989`.
  Inicio con el bot el 02-ene-2027 a las 08:42. Ya esta en
  `destinos_leads.json` como destino de las consultas de padres.
- **Cris**: chat ID `862965710` (OWNER_CHAT_ID), siempre destino.
- **Prueba de entrega real:** el bot le mando un mensaje de prueba a Ana
  (msg_id 210) y a Cris (msg_id 211), ambos ok=True. El bot SI puede
  escribirle a Ana.
- **Trampa al hacer pruebas por curl:** Telegram espera
  `Content-Type: application/json`. Con el default de urllib
  (x-www-form-urlencoded) responde `400 Bad Request: message text is
  empty` aunque el texto si se envie.

## Bot: responder con boton, sin codigos (02-ene-2027)

Cris: "esta cabron estar escribiendo codigos". El comando `/responder <chat_id>`
se elimino del flujo normal: ahora se aprieta un boton y se escribe.

- **El boton "✍️ Responder a este padre"** va en el mensaje de la consulta
  que llega a Cris y a Ana. Su `callback_data` es `resp:<chat_id>`, asi que
  el chat id del padre viaja solo: nadie lo escribe a mano.
- **`callback_responder`** guarda el chat id en
  `ctx.user_data['respondiendo_a']` y pide la respuesta.
- **El siguiente texto del equipo va al padre** tal cual (modo respuesta,
  va antes que cualquier otra ruta del text_handler). Se marca la
  consulta como `respondida` en `consultas.json`.
- **`/cancelar`** sale del modo respuesta si se mando sin querer. Ojo:
  `/cancelar` hace doble cosa: cancela la respuesta en curso, y si no hay
  ninguna, da de baja el digest diario.
- **`/responder <chat_id> <texto>`** sigue existiendo como atajo, pero ya
  no hace falta. Solo lo pueden usar los chats destino.
- Pruebas reales: Ana recibio la consulta con boton (msg_id 223) y Cris
  (224), ambos ok=True.

## PRECIO de la evaluación (02-ene-2027)

Cris: "la evaluación cuesta 1499 con dos o tres sesiones, porque son muchas
preguntas".

- **$1,499 MXN** por evaluación, incluye **2 o 3 sesiones** (muchas preguntas,
  hay que ver cómo rinde en cada una).
- Es el precio de la EVALUACIÓN. La terapia y otros servicios se cotizan
  aparte.
- Ya esta en el bot:
  - `CAPINI_CONTEXTO` (bloque PRECIOS + regla de precios), para que la IA
    lo diga claro cuando lo preguntan.
  - `/servicios` muestra el precio y el boton de agendar.
  - Si la respuesta de la IA menciona el precio, aparece el boton
    "💰 Agendar evaluación — $1,499" (WhatsApp con el texto prellenado).
- **Medicion:** 4/4 preguntas de precio respondieron bien y sin rodeos
  ("¿Cuánto cuesta una evaluación de IQ?", "¿Cuánto cobran por la
  evaluación?", "¿Qué precio tiene el WPPSI?", "¿Y la terapia cuánto
  cuesta?" → la ultima cotiza aparte, correcto).
- **Pendiente que se destraba con esto:** la inversion de ~$20,000 MXN.
  A $1,499 por evaluación hacen falta ~14 evaluaciones para recuperarla.

## Decisiones de arquitectura (no cambiar sin documentar)

- **Vanilla JS** > React/Vue (simplicidad, velocidad para niños)
- **Capacitor** > Cordova
- **GitHub Pages** > hosting propio
- **Web Audio API** > archivos MP3 (para piano)
- **MiniMax image-01** > DALL-E/Stable Diffusion (consistencia con marca)
- **API key separada** > usar la de CeluCenter

## Sesión OpenClaw `cap`

Esta sesión está dedicada exclusivamente a CAPINI. Si Cris pregunta algo de CeluCenter (tiendas, ventas, ERP), debe ir a la sesión `main` o usar `sessions_send` para cruzar info.

**Config del agent:**
- ID: `cap`
- Provider: `minimax-cap` (API key propia)
- Modelo: `MiniMax-M2.7`
- Workspace: `~/clawd/repos/capinimx/`

## Historia reciente

- **26-jun-2026:** commit `83c7309` agrega pestaña Imprimir
- **22-jun-2026:** commit `83e6c59` fix piano alignment pixel-perfect
- **21-jun-2026:** commit `4311501` agrega Memoria Secuencial y Velocidad Visual
- **19-jun-2026:** commit `c29cada` scripts de generación de imágenes
- **18-jun-2026:** commit `43387a9` actualiza info oficial de CAPINI en lobby
- **28-jun-2026:** se creó esta sesión dedicada con API key propia
- **20-nov-2026:** se publica la guia web de Funciones Ejecutivas en
  `contenido_web/presentacion-funciones-ejecutivas/` (control inhibitorio,
  termometro del animo, estrategias y 5 juegos de memoria de trabajo).
  Contenido adaptado de «Las funciones ejecutivas» (Upbility Publications),
  uso educativo no comercial. Se anade tarjeta en el lobby.
  Nota de marca: el turquesa documentado es `#4DB6AC` pero el PNG oficial del
  logo mide `#40B1B7` — queda pendiente decidir cual manda.
