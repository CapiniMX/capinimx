# 🎯 BRIEF — LONA IQ (EVALUACIÓN DE COEFICIENTE INTELECTUAL)

> Servicio estrella de CAPINI. Máximo ROI de la campaña.
> Fecha: 22/Dic/2026 · Actualiza `docs/BRIEF_LONAS.md` (LONA 2) y `docs/PROMPTS_CLAUDE_DESIGN.md`

---

## 1. DECISIÓN DE FORMATO (esto cambió)

El brief original pedía una **lona horizontal de 3 m × 1 m**, pero lo que existe hoy en
`assets/banners/iq/` es una **tarjeta de 30 × 10 cm** (`@page { size: 300mm 100mm; }`).

| Opción | Medida | Uso | Costo aprox. |
|---|---|---|---|
| **A — Lona 3×1 m** | 3000×1000 mm | Bardas y muros | $$$ |
| **B — Tarjeta 30×10 cm** | 300×100 mm | Mostrador, mesa, folleto | $ |

**Recomendación: las dos.** La tarjeta ya está diseñada (3 variantes) y sirve para el mostrador;
lo que falta es la **lona grande** para bardas, que es donde está el alcance de público.

> ⚠️ **Antes de mandar a imprimir, confirma con Ana cuál formato va primero.**
> Este brief desarrolla la lona grande (A) y deja lista la tarjeta (B) como complemento.

---

## 2. DATOS DE LA PIEZA

| Campo | Valor |
|---|---|
| **Pieza** | Lona IQ — Evaluación de Coeficiente Intelectual |
| **Formato** | Horizontal 3:1 |
| **CSS** | `#banner { width: 2400px; height: 800px; }` |
| **Real** | 3000 × 1000 mm (3 m × 1 m) |
| **`@page`** | `@page { size: 3000mm 1000mm; margin: 0; }` |
| **Impresión** | Lona vinílica para exteriores (UV) |
| **Resolución mínima** | 150 DPI a escala real → **17 717 × 5 906 px** |
| **Legibilidad** | 5–10 metros |
| **Archivo fuente** | `assets/banners/iq/Banner-CAPINI-IQ.html` (y variantes) |
| **Destino** | Bardas y muros de Tamazula de Gordiano, Jal. |

---

## 3. RESOLUCIÓN — EL TRAMPA (medido, no estimado)

El CSS del banner es de **2400 × 800 px**. Para llegar a 150 DPI sobre 3000 mm reales
hacen falta 17 717 px de ancho. Midiendo capturas reales con Playwright:

| `deviceScaleFactor` | PNG resultante | DPI reales | ¿Cumple? |
|---|---|---|---|
| 1 | 2400 × 800 | 20.3 | ❌ |
| 2 | 4800 × 1600 | 40.6 | ❌ |
| 3 | 7200 × 2400 | 61.0 | ❌ |
| **7.4** | **17 760 × 5920** | **150** | ✅ |

**Conclusión: `deviceScaleFactor` debe ser ~7.5, no 2 ni 3.** Los scripts actuales
(`capture-banners.js`) usan **2**, así que las capturas que se han generado hasta hoy
**están por debajo del mínimo pedido** (40 DPI = 27% de lo requerido).

### Cómo capturar bien

```js
const ctx = await browser.newContext({
  viewport: { width: 2600, height: 900 },
  deviceScaleFactor: 7.5,          // <- NO 2. Calculado: 17717/2400 = 7.38
});
const page = await ctx.newPage();
await page.goto('file:///.../Banner-CAPINI-IQ.html');
// Neutralizar el auto-escalado: si no, el scale() descuadra la medida
await page.addStyleTag({ content: '#banner{transform:none !important}' });
const banner = await page.$('#banner');
await banner.screenshot({ path: 'out.png', type: 'png' });
```

- `deviceScaleFactor: 7.5` produce archivos PNG muy pesados (~100 MB). **Para la imprenta
  entrega PDF vectorial, no PNG** (ver abajo).
- Con `deviceScaleFactor: 4` → 9600×3200 px = 81 DPI: sirve para **revisión en pantalla**
  y para redes, no para imprimir.

### PDF (lo que va a la imprenta)

```js
await page.pdf({
  path: 'lona-iq.pdf',
  printBackground: true,
  preferCSSPageSize: true,   // <- obligatorio, sin esto sale a Letter
});
```

- **No** pasar `width`/`height`: sobrescriben el `@page`.
- Verificado: con `preferCSSPageSize` el `MediaBox` sale a `1700.88 × 2835.12 pt` en la
  vertical de 600×1000 mm. Para la horizontal de 3000×1000 mm debe dar
  `8503.94 × 2834.65 pt`.
- El PDF conserva el texto **como texto** (`pdftotext` lo extrae), no rasterizado.

---

## 4. CONTENIDO DE LA LONA

### Headline (el más grande de todo el diseño)

> **¿Conoces el verdadero potencial de tu hijo?**

Alternativas si el sector de papelería/bardas lo pide más corto:
- "Mide su potencial. Escalas Wechsler."
- "No adivines. Mide. Evaluación de IQ."
- "Su potencial es real. Solo falta medirlo."

### Subtexto

> Evaluación de Coeficiente Intelectual (IQ) — Escalas Wechsler

### Las 3 escalas (badges con punto rosa)

| Escala | Rango | Badge |
|---|---|---|
| **WPPSI-IV** | 2–7 años | `WPPSI-IV (2–7 años)` |
| **WISC-V** | 6–16 años | `WISC-V (6–16 años)` |
| **WAIS-IV** | adultos | `WAIS-IV (adultos)` |

### Línea de servicio

> Informe profesional detallado — Resultado en 3 sesiones.

### Bloque de contacto (tarjeta rosada, lado derecho)

| Elemento | Dato |
|---|---|
| CTA | **Agenda tu evaluación** |
| Logo | CAPINI — Creciendo Juntos (ver §6, está roto) |
| QR | wa.link/uxx5er → WhatsApp con texto prellenado |
| Teléfono | **3411365236** |
| Redes | **@CAPINImx** |
| Nombre | Psic. Ana María Vargas Hernández |
| Cédula | Céd. Prof. 13246850 |
| Ubicación | Tamazula de Gordiano, Jal. |

### Tono

**Aspiracional pero accesible.** Este servicio va a **papás y adultos**, no a niños:
profesional, con confianza, nunca infantil ni caricaturesco. Que el padre/mamá sienta
que esto es algo que **debe** hacer por su hijo — sin culpa ni presión agresiva.

---

## 5. LAYOUT

```
┌────────────────────────────────────────────────────────────────────────────┐
│ [LOGO] CAPINI     ¿Conoces el verdadero        ┌──────────────────────────┐ │
│ Creciendo         potencial de tu hijo?        │   AGENDA TU              │ │
│ Juntos            ────────────────────────      │   EVALUACIÓN             │ │
│                   Evaluación de Coeficiente     │                          │ │
│                   Intelectual (IQ)              │      [  QR  ]            │ │
│                   ────────────────────────      │                          │ │
│                   ● WPPSI-IV (2–7 años)         │  📲 3411365236           │ │
│                   ● WISC-V (6–16 años)          │  @CAPINImx               │ │
│                   ● WAIS-IV (adultos)           │  ─────────────           │ │
│                   ────────────────────────      │  Psic. Ana María         │ │
│                   ✓ Informe profesional          │  Vargas Hernández       │ │
│                     detallado                     │  Céd. Prof. 13246850    │ │
│                                                │  📍 Tamazula de G., Jal.│ │
│                                                └──────────────────────────┘ │
└────────────────────────────────────────────────────────────────────────────┘
```

- **Left ~70%** — mensaje (headline + subtexto + badges + línea de servicio).
- **Right ~30%** — tarjeta rosada de contacto (CTA + logo + QR + WhatsApp + cédula).
- Elemento decorativo de fondo: **red neuronal / conexiones** muy sutil, no invasivo.
  Es lo que ya hacen las 3 variantes actuales (`#neural` en SVG).

---

## 6. 🔴 PROBLEMAS DETECTADOS (arréglalos antes de imprimir)

### 6.0 — RESUELTO: la lona 3×1 m ya está armada ✅

**Archivo:** `assets/banners/iq/Lona-IQ-3x1.html`
**PDF de imprenta:** `assets/banners/iq/Lona-IQ-3x1.pdf` (MediaBox 3000×1000 mm exactos)
**PNG 150 DPI:** 18000×6000 px = **152.4 DPI** (guardado fuera del repo por peso:
`~/clawd/banners-salida/Lona-IQ-3x1-150dpi.png`)

Lo que se resolvió:
- **Logo vectorizado**: `assets/logo/capini-icono.svg` (y `capini-icono-blanco.svg`),
  generado con **potrace** desde el PNG oficial. Es el ícono de las manos con el
  cerebro rosa, trazado en Bezier: nitido a cualquier resolución.
  El wordmark "CAPINI" + "Creciendo Juntos" se compone **en texto** (Montserrat +
  Mulish), así que también es vectorial.
- **QR local en alta resolución**: `assets/wa-links/wa-link-uxx5er-hi.png` (2400×2400)
- **Dirección completa y horario** agregados al bloque de contacto
- El **logo SVG sigue siendo vectorial en el PDF** (verificado: 0 imágenes del logo,
  solo la foto del QR rasterizada)

> ⚠️ **El wordmark del logo oficial NO se vectorizó**: el "CAPINI" del logo tiene
> textura *distress* y el "Creciendo Juntos" es *script*, imposible de reproducir
> fielmente con trazado automático. Por eso el wordmark se compuso **en texto**.
> **Si Ana tiene el logo en vector (AI/EPS/SVG), úsalo en lugar de esta composición.**

### 6.1 — EL LOGO NO EXISTE en los 3 banners IQ ❌ CRÍTICO → YA ARREGLADO

Cada variante apunta a un archivo que **no está en el repo**:

| Archivo | Logo que pide | ¿Existe? |
|---|---|---|
| `Banner-CAPINI-IQ.html` | `capini_logo_compact.png` | ❌ **NO** |
| `Banner-CAPINI-IQ-rosa.html` | `capini_logo_t.png` | ❌ **NO** |
| `Banner-CAPINI-IQ-print.html` | `capini_logo.png` | ❌ **NO** |

Verificado en el navegador: `naturalWidth: 0` → **el logo NO se renderiza**.
Lo que sí existe:

- `assets/logo/capini-logo-transparent.png` — 500×500, fondo transparente ✅
- `assets/logo/capini-logo.png` — 500×500, fondo blanco ✅

**Arreglo aplicado:** los 3 apuntan ahora a `../../logo/capini-logo-transparent.png`
(ruta relativa desde `assets/banners/iq/` → `assets/logo/`). Verificado: 0 imágenes
rotas en las 3 variantes.

⚠️ **El logo es de 500×500 px.** A 150 DPI sobre una lona de 3 m, un logo de
~300 px de ancho en el diseño mide 300/2400 × 3000 mm = **375 mm reales**, y 500 px
de origen se escalarían a 375 mm = 33.9 DPI. **Se va a ver borroso.**

**Opciones:**
- **(a)** Conseguir el logo en alta resolución (pedirlo a Ana o vectorizarlo) — *recomendado*.
- **(b)** Usar el logo vectorizado (SVG / rehacerlo en código) — sin pérdida de calidad.
- **(c)** Componer el logo en la lona **con código** (el cerebro + las manos en SVG,
  que es solo trazados) en vez de pegarlo como imagen. Los colores son turquesa y rosa
  plano, así que es viable y queda nítido a cualquier resolución.

**500×500 NO alcanza para lona de 3 m.** Esto hay que resolverlo sí o sí.

### 6.2 — El QR se descarga de internet al renderizar ⚠️

Las 3 variantes hacen:

```js
img.src = 'https://api.qrserver.com/v1/create-qr-code/?size=520x520&margin=0&qzone=0&data=' + ...
```

Riesgos: sin internet la lona sale **sin QR**, y la API puede caerse justo cuando
necesitas regenerar el diseño.

**Arreglo aplicado:** los 3 banners usan ahora el QR local
`assets/wa-links/wa-link-uxx5er.png` (300×300). Para la lona de 3 m se generó además
`assets/wa-links/wa-link-uxx5er-hi.png` (2400×2400, con `error_correction=H`).

El QR **decodifica desde la captura de la lona renderizada** (verificado con pyzbar
sobre el PNG de 4800×1600): devuelve `https://wa.link/uxx5er`.

Destino verificado del QR del IQ:
```
https://wa.link/uxx5er → https://api.whatsapp.com/send?phone=5213411365236
  &text=Me interesa saber el IQ de mi hijo/hija! ...
```

### 6.3 — Falta la dirección completa y el horario

El bloque `.loc` dice solo "Tamazula de Gordiano, Jal.". Si sobra espacio:
`Ricardo Flores Magón #7 · 9:00 AM – 6:00 PM`.

### 6.4 — Verificar que el logo y el QR aparezcan UNA sola vez

El skill `capini-print-banners` lo pide como checklist. El script
`assets/banners/add-logo-qr.js` **no es idempotente** y **no aplica a los banners IQ**
(sólo a los 5 de `capini-psicologia/`). **Para los banners IQ, edita el HTML a mano.**

### 6.5 — La lona NO usa el script `add-logo-qr.js`

La lona 3×1 m (`Lona-IQ-3x1.html`) trae el ícono y el QR **directos en el markup**
(`<img src="../../logo/capini-icono.svg">` y `<img src="../../wa-links/wa-link-uxx5er-hi.png">`),
sin script. No corras `add-logo-qr.js` sobre ella.

---

## 6.6 — Cómo se generó el logo vectorizado

`docs/vectorize-logo.py` (requiere `potrace`: `brew install potrace`).

```bash
cd docs && python3 vectorize-logo.py
```

Trampas de potrace que costaron tiempo (no las repitas):
1. **`-b` es el flag del backend**, no "background": `potrace -b svg ...` (no `-b pbm`).
2. **potrace espera NEGRO = figura.** Si guardas la máscara con la figura en blanco,
   sale un bloque negro.
3. **El `<g transform>` de potrace es obligatorio.** Sus coordenadas van multiplicadas
   ×10 con la Y volteada; si extraes solo los `d` de los `<path>` y pierdes el
   `<g>`, las curvas salen volteadas y fuera de lugar.
4. potrace emite `<g transform="translate(0,H) scale(s,-s)">` — hay que conservarlo
   tal cual en el SVG final.

---

## 7. CHECKLIST ANTES DE ENTREGAR A LA IMPRENTA

- [ ] El logo carga (`naturalWidth > 0`) y se ve **nítido** (revisar §6.1)
- [ ] El QR es un **archivo local** en el repo, no una llamada a la API
- [ ] El QR **escaneado con un teléfono real** abre WhatsApp con el texto prellenado
- [ ] El PDF sale con `MediaBox` de **3000 × 1000 mm**
- [ ] La resolución cumple 150 DPI: `px_ancho / (3000/25.4) ≥ 150`
- [ ] El texto sigue siendo texto en el PDF (`pdftotext lona-iq.pdf -` devuelve contenido)
- [ ] Cédula, WhatsApp y @CAPINImx visibles y legibles
- [ ] Headline legible a 5–10 m (prueba: reduce la captura al 25% y léela)
- [ ] Logo y QR aparecen **una sola vez** cada uno
- [ ] Turquesa dominante, rosa complementario, nada saturado ni infantil
- [ ] Revisión en **390 px de ancho** (móvil) y pantalla completa

---

## 8. PENDIENTES CON ANA

- [ ] **Precio de la evaluación de IQ** → falta para calcular el ROI contra los ~$20 000 MXN
      de inversión pendiente. *Es el dato que define si esta lona se justifica.*
- [ ] ¿Foto de ella en la lona? (hoy solo nombre + cédula)
- [ ] ¿Formato primero: lona 3×1 m o tarjeta 30×10 cm?
- [ ] ¿Y las lonas en qué puntos del pueblo? (bardas exactas)
- [ ] Cotización de impresión en Tamazula
- [ ] **Logo en alta resolución** (ver §6.1) — sin esto no hay lona de 3 m

---

## 9. COPY PARA REDES (borrador)

> **¿Conoces el verdadero potencial de tu hijo?**
> Evaluación de Coeficiente Intelectual con las escalas Wechsler:
> WPPSI-IV (2–7 años) · WISC-V (6–16 años) · WAIS-IV (adultos).
> Informe profesional detallado. Agenda tu evaluación.
> 📲 3411365236 · @CAPINImx

---

*Brief preparado por Capini · 22/Dic/2026*
*Datos de marca: `docs/BRAND_CAPINIMX.md` · Campaña: `docs/BRIEF_LONAS.md`*
