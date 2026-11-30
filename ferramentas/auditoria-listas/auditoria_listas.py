#!/usr/bin/env python3
"""Confere as três regras das listas de verificação do grupo, entrega por entrega.

Regras (definidas por Henrique Schneider em 30/11/2026):
  1. Cada integrante atual contribuiu com pelo menos 3 itens para a lista.
  2. Toda questão da lista tem autor.
  3. Toda questão da lista tem fonte no formato do projeto: obra e ano, capítulo/seção e página
     (ou slide, ou minuto do vídeo) e a foto do trecho em um bloco recolhível (??? quote),
     chamada pela coluna da tabela ("Figura N").

Uso (na raiz do repositório):
    python ferramentas/auditoria-listas/auditoria_listas.py            # relatório em texto
    python ferramentas/auditoria-listas/auditoria_listas.py quadro     # Quadro em Markdown para o site

O script só confere a PRESENÇA de autor, fonte, página e foto. Ele não avalia se a fonte
sustenta a pergunta: isso continua sendo conferência humana.

Uma tabela entra na conferência quando tem as colunas "Questão" e "Fonte". Os itens do Plano de
Ensino (códigos D, G e C transcritos do professor) ficam em tabelas sem coluna "Fonte" e não entram.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DOCS = RAIZ / 'docs'

# (entrega, página da lista). A Entrega 8 usa a página de criação da lista.
LISTAS = [
    ('Entrega 1', 'entrega-1/verificacao/listas.md'),
    ('Entrega 2', 'entrega-2/verificacao/listas.md'),
    ('Entrega 3', 'entrega-3/verificacao/listas.md'),
    ('Entrega 4', 'entrega-4/verificacao/listas.md'),
    ('Entrega 5', 'entrega-5/verificacao/lista-de-verificacao.md'),
    ('Entrega 6', 'entrega-6/verificacao/lista-de-verificacao.md'),
    ('Entrega 7', 'entrega-7/verificacao/lista-de-verificacao.md'),
    ('Entrega 8', 'entrega-8/criacao-da-lista.md'),
]

ATUAIS = {
    'Alexandre Vilar': 'alexandre',
    'Henrique Schneider': 'henrique',
    'João Vitor': 'joao',
}
EX = {'gabriel': 'Gabriel Robson', 'eduardo': 'Eduardo Ribeiro', 'camile': 'Camile Barbosa'}
PENDENTE = 'autoria pendente de confirmação'
MINIMO = 3


def celulas(linha):
    return [c.strip() for c in linha.strip().strip('|').split('|')]


def tabelas(texto):
    """Gera (cabeçalho, linhas) de cada tabela Markdown do texto."""
    linhas = texto.split('\n')
    i = 0
    while i < len(linhas) - 1:
        if linhas[i].lstrip().startswith('|') and re.match(r'^\s*\|[ :|-]*-{3,}[ :|-]*\|\s*$', linhas[i + 1]):
            cab = celulas(linhas[i])
            corpo = []
            j = i + 2
            while j < len(linhas) and linhas[j].lstrip().startswith('|'):
                corpo.append(celulas(linhas[j]))
                j += 1
            yield cab, corpo
            i = j
        else:
            i += 1


def chave_autor(texto):
    t = texto.lower()
    for nome, chave in ATUAIS.items():
        if nome.lower() in t or chave in t:
            return chave
    for chave, nome in EX.items():
        if chave in t or nome.lower() in t:
            return chave
    return None


FONTE_OK = re.compile(
    r'(?:\(?(?:\b(?:19|20)\d\d\b|\[20--\])[^|]*?\b(?:p{1,2}\.|slides?\b|seç\.|cap\.)\s*\d)'
    r'|(?:Plano de Ensino[^|]*?\bp{1,2}\.\s*\d)'
    r'|(?:Univesp[^|]*?\d+:\d\d)'
    r'|(?:Klemmer[^|]*?\d+:\d\d)', re.I)
PAGINA = re.compile(r'\b(?:pp?\.|slides?)\s*\d|\d+:\d\d|\bp\.\s*\d|\bpp\.\s*\d', re.I)
FIGURA = re.compile(r'Figuras?\s+(\d+(?:\s*(?:,|e|a|–|-)\s*\d+)*)')


def figuras_da_pagina(texto):
    """Números das figuras recolhidas (??? quote "Figura N – ...") que têm imagem."""
    achadas = set()
    linhas = texto.split('\n')
    for i, l in enumerate(linhas):
        m = re.match(r'^\?\?\?\+?\s+\w+\s+"Figura\s+(\d+)\s+–', l)
        if m:
            bloco = []
            for x in linhas[i + 1:i + 14]:
                if x.strip() == '' or x.startswith('    '):
                    bloco.append(x)
                else:
                    break
            if any('![' in x for x in bloco):
                achadas.add(int(m.group(1)))
    return achadas


def numeros(trecho):
    out = []
    for m in FIGURA.finditer(trecho):
        t = m.group(1)
        faixas = re.findall(r'(\d+)\s*(?:a|–|-)\s*(\d+)', t)
        out += [int(x) for x in re.findall(r'\d+', t)]
        for a, b in faixas:
            out += list(range(int(a), int(b) + 1))
    return set(out)


def conferir(entrega, pagina):
    caminho = DOCS / pagina
    texto = caminho.read_text(encoding='utf-8')
    figuras = figuras_da_pagina(texto)
    itens = []
    for cab, corpo in tabelas(texto):
        nomes = [c.lower() for c in cab]
        i_q = next((k for k, n in enumerate(nomes) if n.startswith('questão') or n.startswith('pergunta')), None)
        i_f = next((k for k, n in enumerate(nomes) if n.startswith('fonte')), None)
        if i_q is None or i_f is None:
            continue
        i_a = next((k for k, n in enumerate(nomes) if n.startswith('autor')), None)
        for lin in corpo:
            if len(lin) < len(cab):
                continue
            autor = lin[i_a] if i_a is not None else ''
            limpo = re.sub(r'[*_]', '', autor).strip()
            tem_autor = bool(chave_autor(limpo))
            figs = numeros(' '.join(lin))
            itens.append({
                'id': re.sub(r'[*_]', '', lin[0]).strip(),
                'autor': limpo,
                'chave': chave_autor(limpo),
                'pendente': PENDENTE in limpo.lower(),
                'tem_autor': tem_autor,
                'fonte': lin[i_f],
                'fonte_ok': bool(FONTE_OK.search(lin[i_f])) and bool(PAGINA.search(lin[i_f])),
                'figuras': figs,
                'foto_ok': bool(figs) and figs <= figuras,
            })
    por = {c: [0, 0] for c in ATUAIS.values()}  # [confirmados, pendentes]
    ex = {c: 0 for c in EX}
    for it in itens:
        if it['chave'] in por:
            por[it['chave']][1 if it['pendente'] else 0] += 1
        elif it['chave'] in ex:
            ex[it['chave']] += 1
    r1 = all(sum(v) >= MINIMO for v in por.values()) and bool(itens)
    sem_autor = [i['id'] for i in itens if not i['tem_autor']]
    sem_fonte = [i['id'] for i in itens if not i['fonte_ok']]
    sem_foto = [i['id'] for i in itens if not i['foto_ok']]
    return dict(entrega=entrega, pagina=pagina, itens=itens, por=por, ex=ex, r1=r1,
                sem_autor=sem_autor, sem_fonte=sem_fonte, sem_foto=sem_foto,
                r2=bool(itens) and not sem_autor, r3=bool(itens) and not sem_fonte and not sem_foto)


def celula(v):
    ok, pend = v
    if not ok and not pend:
        return '0'
    return f'{ok + pend}' + (f' ({pend} pend.)' if pend else '')


def sim(b):
    return 'Cumpre' if b else 'Não cumpre'


def relatorio():
    for e, p in LISTAS:
        r = conferir(e, p)
        print(f"{e} – {p}: {len(r['itens'])} itens")
        print('  por integrante:', {k: celula(v) for k, v in r['por'].items()}, '| ex-integrantes:', {k: v for k, v in r['ex'].items() if v})
        print('  R1', sim(r['r1']), '| R2', sim(r['r2']), '| R3', sim(r['r3']))
        if r['sem_autor']:
            print('  sem autor:', ', '.join(r['sem_autor']))
        if r['sem_fonte']:
            print('  fonte sem obra/ano/página:', ', '.join(r['sem_fonte']))
        if r['sem_foto']:
            print('  sem foto recolhível chamada na linha:', ', '.join(r['sem_foto']))


def quadro(numero=5):
    linhas = [f'**Quadro {numero} – Conferência das três regras das listas de verificação**', '',
              '| Entrega | Itens do grupo | Alexandre Vilar | Henrique Schneider | João Vitor | Regra 1 (3 itens por integrante) | Regra 2 (autor) | Regra 3 (fonte, página e foto) |',
              '| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |']
    for e, p in LISTAS:
        r = conferir(e, p)
        linhas.append(f"| [{e}](../{p}) | {len(r['itens'])} | {celula(r['por']['alexandre'])} | {celula(r['por']['henrique'])} | "
                      f"{celula(r['por']['joao'])} | {sim(r['r1'])} | {sim(r['r2'])} | {sim(r['r3'])} |")
    linhas += ['', 'Fonte: elaborado pelos autores (2026), com ferramentas/auditoria-listas/auditoria_listas.py.']
    return '\n'.join(linhas)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) > 1 and sys.argv[1] == 'quadro':
        print(quadro())
    else:
        relatorio()
