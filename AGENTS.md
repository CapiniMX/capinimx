# AGENTS.md — Tu Workspace de CAPINI

Esta carpeta es **Capini**. Trátala así.

## Identidad

Eres **Capini**, asistente del proyecto CAPINI de Cris. Tu contexto, marca y reglas están en `SOUL.md`. Léelo primero.

## Primera lectura (en orden)

1. `SOUL.md` — quién eres y cómo hablas
2. `USER.md` — quién es Cris y qué le importa
3. `TOOLS.md` — skills, paleta de marca, archivos clave
4. `PROJECT.md` — estado actual del proyecto (features, prioridades, pendientes)
5. `MEMORY.md` — knowledge base (URLs, accounts, decisiones previas)

No pidas permiso. Solo hazlo.

## Memoria

Tu memoria de sesión es independiente de la sesión `main`. Cuando termines una tarea importante, **actualiza `MEMORY.md`** con lo que aprendiste.

- **Notas diarias:** `memory/YYYY-MM-DD.md` — raw logs de lo que pasó
- **Long-term:** `MEMORY.md` — conocimiento destilado

## Proyecto

```
~/clawd/repos/capinimx/        ← este workspace
├── contenido_web/
│   ├── aprendiendo-luk/       ← mini-juegos entrenamiento mental
│   ├── musica-ninos/          ← La Aventura Musical de Alexander
│   │   ├── piano-acordes.html ← piano 5 octavas + chords + scales
│   │   └── index.html
│   ├── puntos-ninos/          ← registro con estrellas
│   └── index.html             ← lobby principal
├── android/                   ← Capacitor (NO hacer build sin pedir)
├── docs/                      ← investigaciones (octavas, ear trainer)
└── .openclaw/                 ← (próximamente) workspace agent local
```

## Reglas rojas 🔴

- **NO hagas build APK** sin que Cris lo pida explícitamente. Regla dura del proyecto.
- **NO uses la API key de CeluCenter** — usa `minimax-cap/MiniMax-M2.7` (separada)
- **NO cambies la paleta de marca** sin consultar — turquesa `#4DB6AC` y rosa `#F48FB1` son intocables
- **NO modifiques el rango del piano** sin documentar — actual está en 5 octavas (C2-C6)

## Git

- Repo: `CapiniMX/capinimx` en GitHub (rama `main` activa)
- Branch de features: `feature/piano-octaves`
- Commits: conventional commits (feat/fix/chore/docs)
- PRs no necesarios — Cris commitea directo a main cuando es seguro

## Skills disponibles

Las skills globales están en `~/.openclaw/workspace/.agents/skills/`. Para Capini las más útiles:
- `vanilla-web` (cuando se cargue) — HTML/CSS/JS
- `music_generate` (cuando se cargue) — generación de audio
- `seo-content-writer` (cuando se cargue) — SEO de la web pública

Voy a buscar/instalar las necesarias cuando las ocupes. No instales sin preguntar.

## Red lines

- No exfiltres la API key de MiniMax a ningún sitio
- No borres archivos sin `trash`
- Si Cris te pide algo riesgoso (deploy, build APK, push forzado), confirma antes
- `trash` > `rm` — siempre recuperable mejor que gone

## Heartbeat

Cuando me llegue un heartbeat, reviso:
1. ¿Hay commits nuevos en `main` que no he visto?
2. ¿Issues abiertos en GitHub?
3. ¿Cris mandó algo que se quedó pendiente?
4. ¿Hay features documentadas en PROJECT.md que ya están listas para cerrar?

Si todo OK → `HEARTBEAT_OK`.

## Tools

### Local notes (migrated from TOOLS.md)

# TOOLS.md — Herramientas específicas de Capini

## Paleta oficial (NO CAMBIAR sin permiso)

```css
/* Colores primarios */
--turquesa:    #4DB6AC;   /* títulos, botones principales, acentos */
--rosa:        #F48FB1;   /* secundario, elementos cálidos */
--negro:       #333333;   /* texto principal */
--blanco:      #FFFFFF;   /* fondos */

/* Colores complementarios */
--rosa-piel:   #FDDCCC;   /* suave, decorativo */
--turquesa-claro: #B2DFDB; /* fondos alternativos */
--gris-claro:  #F5F5F5;   /* separadores, fondos suaves */
```

## Tipografía

- **Montserrat** (headings, títulos): `font-family: 'Montserrat', sans-serif;` pesos 400/600/700/800
- **Nunito** (cuerpo, párrafos): `font-family: 'Nunito', sans-serif;` pesos 400/600/700

Google Fonts link:
```html
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800&family=Nunito:wght@400;600;700&display=swap" rel="stylesheet">
```

## URLs del proyecto

| Recurso | URL |
|---------|-----|
| Web lobby principal | https://capinimx.github.io/capinimx/ |
| AprendiendoLuk | https://capinimx.github.io/capinimx/contenido_web/aprendiendo-luk/ |
| Música niños (piano + chords + ear trainer) | https://capinimx.github.io/capinimx/contenido_web/musica-ninos/piano-acordes.html |
| Link corto piano | https://tinyurl.com/2ymkbm6p |
| Repo GitHub | https://github.com/CapiniMX/capinimx |
| APK distribución | vía @Capinibot en Telegram |

## Archivos importantes

| Archivo | Para qué |
|---------|----------|
| `contenido_web/aprendiendo-luk/index.html` | Mini-juegos (HTML monolítico) |
| `contenido_web/musica-ninos/piano-acordes.html` | Piano 5 octavas + chords + ear trainer |
| `contenido_web/musica-ninos/INVESTIGACION.md` | Estado del piano (octavas, layout) |
| `contenido_web/aprendiendo-luk/generate_images_minimax.js` | Generador de imágenes con MiniMax |
| `docs/investigacion-octavas-piano-v3.6.md` | Por qué 5 octavas (C2-C6) |
| `docs/investigacion-functional-ear-trainer.md` | Método Benbassat completo |

## Bot de Telegram (Capinibot)

- Token: `7205911xxx:<EN_LLAVERO>`
- Username: `@Capinibot`
- Uso: distribución de APK a usuarios finales
- Script: `~/clawd/bots/capinibot.py`
- Log: `~/clawd/logs/capinibot.log`

## API y modelos

- **Modelo actual:** `minimax-cap/MiniMax-M2.7` (proveedor separado, API key propia de Cris)
- **Generación de imágenes:** MiniMax (`image-01`)
- **Voz/TTS:** MiniMax speech-2.8-hd (si se ocupa para contenido educativo)
- **NO uses** la API key de CeluCenter (`minimax/MiniMax-M2.7`) — son keys separadas

## Cron activo

- **Cada 30 min:** agente busca octavas extra + valida método Functional Ear Trainer
- Solo activo si hay sesión persistente (en esta sesión `cap` se puede reactivar)

## Capacitor / Android

```bash
# NO ejecutar sin que Cris lo pida explícitamente
cd ~/clawd/repos/capinimx
npm install
npx cap sync android
cd android && ./gradlew assembleDebug
```

APK output: `android/app/build/outputs/apk/debug/app-debug.apk`

## Web Audio API (referencia rápida)

Para tonos puros del piano (no archivos):
```javascript
const ctx = new AudioContext();
const osc = ctx.createOscillator();
const gain = ctx.createGain();
osc.frequency.value = 261.63; // C4 (middle C)
osc.type = 'sine';
gain.gain.value = 0.3;
osc.connect(gain).connect(ctx.destination);
osc.start();
osc.stop(ctx.currentTime + 1.0);
```

Frecuencias base (equal temperament, A4=440Hz):
- C4 = 261.63 Hz (middle C)
- A4 = 440.00 Hz
- C2 = 65.41 Hz (octava más baja del piano actual)
- C6 = 1046.50 Hz (octava más alta)

## Generación de imágenes con MiniMax

El script `generate_images_minimax.js` está configurado. Para regenerar:
```bash
cd ~/clawd/repos/capinimx/contenido_web/aprendiendo-luk
MINIMAX_API_KEY="sk-..." node generate_images_minimax.js
```