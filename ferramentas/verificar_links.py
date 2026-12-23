"""Confere se os links relativos dos Markdown e HTML versionados existem no índice do Git."""
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
from posixpath import normpath
from urllib.parse import unquote

RAIZ = Path(__file__).resolve().parents[1]
nomes = set(filter(None, subprocess.run(['git', '-C', str(RAIZ), 'ls-files', '-z'], capture_output=True, check=True).stdout.decode('utf8').split('\0')))
pastas = {str(p) for n in nomes for p in PurePosixPath(n).parents}
falhas = []
for nome in sorted(nomes):
    if nome.endswith('.md'):
        padrao = r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"'
    elif nome.endswith('index.html'):
        padrao = r'(?:src|href)="([^"]+)"'
    else:
        continue
    for m in re.finditer(padrao, (RAIZ / nome).read_text(encoding='utf-8-sig')):
        alvo = unquote(next(filter(None, m.groups()), '').split('#')[0].split('?')[0])
        if not alvo or re.match(r'[a-z]+:|/|\$', alvo):
            continue
        destino = normpath(str(PurePosixPath(nome).parent / alvo))
        if destino.startswith('fluig-knowledge/sources/'):
            continue  # Fontes de terceiros não são publicadas. A ficha traz o link original.
        if destino not in nomes and destino not in pastas:
            falhas.append(f'{nome} -> {alvo}')
print('\n'.join(falhas))
print(len(falhas), 'links quebrados')
sys.exit(bool(falhas))
