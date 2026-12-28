# claude-mem en OpenClaw (memoria persistente entre sesiones)

Estado: **instalado, parcheado y funcionando** (28/dic/2026)

## Donde vive

- Extension: `~/.openclaw/extensions/claude-mem` (kind: `memory`)
- Worker: puerto **37701** - Web UI: http://127.0.0.1:37701
- DB: `~/.claude-mem/claude-mem.db` (SQLite)
- Config OpenClaw: `plugins.entries.claude-mem` con workerPort 37701, project openclaw, syncMemoryFile true

## Que hace

Es el **memory slot** del gateway de OpenClaw:

- Graba observaciones de cada sesion (archivos leidos, editados, comandos, decisiones)
- Las inyecta al prompt de la sesion siguiente via el hook `before_prompt_build`
- Encola to-dos con `work_state_write` / `work_state_read`

## El parche (lo importante)

**Sin el parche NO funciona para OpenClaw.**

El worker deriva el nombre del proyecto del cwd que recibe. La version original del
plugin de OpenClaw no mandaba cwd, asi que el worker usaba el suyo (el del gateway,
~/.openclaw) y todas las sesiones de todos los agentes caian en el mismo bucket
.openclaw.

Pero el plugin pide al inject los proyectos openclaw y openclaw-<agentId>, que no
existen. Resultado: la inyeccion nunca encontraba nada y el agente **no recibia
contexto entre sesiones**.

El parche hace que el plugin mande el cwd real del workspace en /api/sessions/init.
Con cwd presente el worker respeta el nombre de proyecto que envia el plugin, y cada
agente queda en su propio bucket: openclaw-cap, openclaw-main, openclaw-bitrix24...

**Verificado:** con cwd el project queda openclaw-cap; sin cwd queda .openclaw.

### Reaplicarlo

```bash
python3 docs/claude-mem-patch.py
```

El script hace backup, parchea, valida sintaxis con node --check y recarga el plugin.
**Hay que reaplicarlo si claude-mem se actualiza**: el archivo parcheado vive en
dist/index.js y se sobrescribe.

## Consultas desde OpenClaw

El worker **no expone MCP** (/v1/mcp no existe; el catalogo reporta mcp:0).
Se consulta por HTTP:

| Que | Como |
|---|---|
| Timeline | `GET /api/context/inject?projects=openclaw,openclaw-cap` |
| Busqueda | `GET /api/search?query=<texto>&project=openclaw-cap` |
| Proyectos | `GET /api/projects` |

## Reparto con MEMORY.md

- MEMORY.md = fuente de verdad del repo. Va versionada en git, viaja con el
  proyecto y la lee cualquier agente. **No se toca.**
- claude-mem = capa de captura automatica entre sesiones. Guarda el detalle fino
  (que se leyo, que se corrio) que en MEMORY.md no cabe.

Historial migrado: las 31 observaciones de CAPINI que estaban en .openclaw se
movieron a openclaw-cap (backup: ~/.claude-mem/claude-mem.db.bak-migracion).
