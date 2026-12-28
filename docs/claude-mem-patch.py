#!/usr/bin/env python3
"""Reaplica el parche al plugin claude-mem de OpenClaw.

POR QUE: el worker de claude-mem deriva el nombre del proyecto del cwd del
gateway (~/.openclaw) cuando la peticion NO trae cwd. Sin eso, todas las
sesiones de OpenClaw (cap, main, bitrix24...) caen en el mismo bucket
y el agente NUNCA recibe contexto entre sesiones: el plugin pide los
proyectos "openclaw" y "openclaw-<agentId>" pero lo guardado se llama
otra cosa, asi que la inyeccion nunca encuentra nada.

EL PARCHE hace que el plugin mande el cwd real del workspace en
/api/sessions/init. Con cwd presente, el worker respeta el nombre de
proyecto que envia el plugin => cada agente OpenClaw tiene su propio
bucket (openclaw-cap, openclaw-main...) y la inyeccion funciona.

USO:      python3 docs/claude-mem-patch.py
REAPLICA: openclaw plugins reload claude-mem

COMPROBADO: con cwd -> project=openclaw-cap ; sin cwd -> project=.openclaw
"""

import os, shutil, subprocess, sys

P = os.path.expanduser('~/.openclaw/extensions/claude-mem/dist/index.js')

if not os.path.exists(P):
    sys.exit('No existe ' + P)

s = open(P, encoding='utf-8').read()

if 'function wq(t)' in s:
    print('Ya esta parcheado. Nada que hacer.')
    sys.exit(0)

shutil.copy(P, P + '.bak-prepatch')

# 1) helper wq(): nombre del proyecto a partir del workspaceDir
i = s.find('function g(t){')
assert i > 0, 'No se encontro g(): el plugin cambio, revisar el parche'
fin = s.find('}', i) + 1
helper = ('function wq(t){if(!t||typeof t.workspaceDir!==chr34stringchr34)return null;}'
          'let e=t.workspaceDir.split(chr34/chr34).filter(Boolean).pop();return e||null}')
helper = helper.replace('chr34stringchr34', chr(34)).replace('chr34', chr(34))
s = s[:fin] + helper + s[fin:]

# 2) sessions/init: enviar el cwd real del workspace
a2 = 'platformSource:X,...c?{nativePromptId:c}:{}}'
assert a2 in s, 'No se encontro la llamada a sessions/init'
b2 = ('platformSource:X,cwd:t&&typeof t.workspaceDir===' + chr(34) + 'string' + chr(34)
      + '?t.workspaceDir:undefined,...c?{nativePromptId:c}:{}}')
s = s.replace(a2, b2, 1)

# 3) inyeccion: pedir tambien el proyecto del workspace
a3 = 'async function j(t){let n=[i],s=t?g(t):null;s&&s!==i&&n.push(s);'
assert a3 in s, 'No se encontro j()'
b3 = a3 + 'let w=wq(t);w&&!n.includes(w)&&n.push(w);'
s = s.replace(a3, b3, 1)

open(P, 'w', encoding='utf-8').write(s)
print('Parche aplicado a', P)

r = subprocess.run(['node', '--check', P], capture_output=True, text=True)
if r.returncode != 0:
    shutil.copy(P + '.bak-prepatch', P)
    sys.exit('Sintaxis invalida, se restauro el backup: ' + r.stderr)
print('Sintaxis OK')

subprocess.run(['openclaw', 'plugins', 'reload', 'claude-mem'])
print('Plugin recargado.')
