"""Recusa publicação com segredo, dado pessoal ou termo de cliente.

Lê os arquivos do índice do Git, inclusive o conteúdo dos ZIPs.
Sai com código 1 se encontrar algo ou se não conseguir verificar.
"""
import html
import io
import re
import subprocess
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
LISTA = RAIZ / 'termos-privados.local.txt'
MAX_ARQUIVO = 10 * 1024 * 1024
MAX_NIVEL = 3
PROIBIDOS = re.compile(r'(?i)(^|/)(\.env[^/]*|[^/]*\.local\.[^/]*|sources|workspace(-luna)?|teste-(config|luna)|p2|rag/cliente)(/|$)|\.(jar|class|pem|key|pfx|p12|npz|log)$')
REGRAS = {
    'chave privada': rb'-----BEGIN [A-Z ]*PRIVATE KEY',
    'token conhecido': rb'\bgh[pousr]_[A-Za-z0-9]{30,}|\bgithub_pat_\w{30,}|\bAKIA[0-9A-Z]{16}\b|\bxox[abp]-[\w-]{10,}|\bAIza[\w-]{35}|\bsk-[A-Za-z0-9_-]{20,}|\beyJ[\w-]{15,}\.eyJ',
    'credencial literal': rb'(?i)\b(?:password|passwd|senha|secret|token|api_?key)["\']?\s*[:=]\s*["\'][^"\'\s]{4,}["\']',
    'credencial em XML': rb'(?i)<(password|senha|secret|token|api_?key)>[^<\s]{4,}</',
    'e-mail': rb'\b[\w.+-]+@(?!example\.(?:invalid|com)\b)[\w-]+(?:\.[\w-]+)*\.(?:com|br|net|org|io|dev|gov|edu)\b',
    'CPF ou CNPJ': rb'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b',
    'IP interno': rb'\b(?:10\.\d{1,3}|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b',
    'caminho de usuario': rb'(?i)[a-z]:[\\/]+users[\\/]+[a-z0-9]',
}


def termo(t):
    """Número curto exige limite para não casar com trecho de hash."""
    p = re.escape(t.encode())
    return rb'(?<![0-9a-f])' + p + rb'(?![0-9a-f])' if t.isdigit() else p


def regras(termos):
    todas = {k: re.compile(v) for k, v in REGRAS.items()}
    if termos:
        todas['termo privado'] = re.compile(b'|'.join(termo(t) for t in termos), re.I)
    return todas


def examinar(nome, dados, padroes, nivel=0):
    """Devolve (arquivo, motivo). Nunca devolve o valor encontrado."""
    formas = [nome.encode(), dados, html.unescape(dados.decode('latin-1')).encode('latin-1', 'ignore')]
    if dados[:2] in (b'\xff\xfe', b'\xfe\xff'):
        formas.append(dados.decode('utf-16', 'ignore').encode())
    achados = [(nome, motivo) for motivo, p in padroes.items() if any(p.search(f) for f in formas)]
    if PROIBIDOS.search(nome.replace('!', '/')):
        achados.append((nome, 'arquivo que não deve ser publicado'))
    if len(dados) > MAX_ARQUIVO:
        achados.append((nome, 'arquivo acima de 10 MB'))
    if dados[:4] == b'PK\x03\x04' or nome.lower().endswith('.zip'):
        if nivel >= MAX_NIVEL:
            return achados + [(nome, 'ZIP aninhado demais para verificar')]
        try:
            with zipfile.ZipFile(io.BytesIO(dados)) as z:
                if sum(i.file_size for i in z.infolist()) > 20 * MAX_ARQUIVO:
                    return achados + [(nome, 'ZIP grande demais para verificar')]
                for item in z.namelist():
                    achados += examinar(nome + '!' + item, z.read(item), padroes, nivel + 1)
        except (zipfile.BadZipFile, RuntimeError):
            achados.append((nome, 'ZIP ilegível'))
    return achados


def main():
    termos = []
    if LISTA.is_file():
        termos = [t.strip() for t in LISTA.read_text(encoding='utf-8-sig').splitlines() if t.strip()]
    if not termos and '--sem-lista' not in sys.argv:
        print('termos-privados.local.txt ausente ou vazio. Crie a lista ou use --sem-lista.')
        return 1
    saida = subprocess.run(['git', '-C', str(RAIZ), 'ls-files', '-z', '--cached'], capture_output=True, check=True).stdout
    nomes = [n for n in saida.decode('utf8').split('\0') if n]
    if not nomes:
        print('Nenhum arquivo no índice do Git. Execute git add antes.')
        return 1
    # Lê do índice, que é o que será enviado, e não da pasta de trabalho.
    lote = subprocess.run(['git', '-C', str(RAIZ), 'cat-file', '--batch'], input='\n'.join(':' + n for n in nomes).encode('utf8') + b'\n', capture_output=True, check=True).stdout
    padroes, achados, pos, total = regras(termos), [], 0, 0
    for nome in nomes:
        fim = lote.index(b'\n', pos)
        cabecalho = lote[pos:fim].split()
        if len(cabecalho) != 3 or cabecalho[1] != b'blob':
            raise ValueError('Não foi possível ler ' + nome)
        tamanho = int(cabecalho[2])
        achados += examinar(nome, lote[fim + 1:fim + 1 + tamanho], padroes)
        pos = fim + tamanho + 2
        total += tamanho
    for nome, motivo in achados:
        print(f'RECUSADO {motivo}: {nome}')
    print(f'{len(nomes)} arquivos, {total / 1048576:.1f} MB, {len(achados)} problemas')
    return 1 if achados else 0


if __name__ == '__main__':
    sys.exit(main())
