#!/usr/bin/env python3
"""Contrato de investigação compartilhado da Inteligência Científica.

Transforma um registro de investigação (JSON) em dossiê Markdown + JSON
com hash de proveniência. Mesmo contrato em qualquer domínio: conjecturas
biológicas, metalurgia, fitofarma, território. Sem motor privado: isto é
o formato público de registrar afirmação, rival, evidência, critério
prévio, resultado e limite.

Uso:
    python3 investigacao.py entrada.json --saida diretorio/
"""
import argparse, hashlib, json, pathlib, sys

CAMPOS_OBRIGATORIOS = [
    "dominio", "titulo", "afirmacao", "pergunta_menor", "explicacao_rival",
    "evidencia_disponivel", "o_que_dado_publico_decide",
    "o_que_exige_coleta_ou_infraestrutura", "criterio_previo",
    "resultado", "limite", "consequencia", "proximo_passo", "dono_proximo_passo",
]

def validar(reg):
    faltando = [c for c in CAMPOS_OBRIGATORIOS if not str(reg.get(c, "")).strip()]
    if faltando:
        raise SystemExit(f"Campos obrigatórios vazios: {', '.join(faltando)}")
    return reg

def render(reg):
    linhas = [f"# {reg['titulo']}", "", f"**Domínio:** {reg['dominio']}", ""]
    rotulos = [
        ("afirmacao", "Afirmação investigada"),
        ("pergunta_menor", "Pergunta menor verificável"),
        ("explicacao_rival", "Explicação rival"),
        ("evidencia_disponivel", "Evidência disponível"),
        ("o_que_dado_publico_decide", "O que o dado público já decide"),
        ("o_que_exige_coleta_ou_infraestrutura", "O que exige coleta ou infraestrutura"),
        ("criterio_previo", "Critério definido antes do teste"),
        ("resultado", "Resultado"),
        ("limite", "O que o resultado não permite afirmar"),
        ("consequencia", "Consequência para a investigação"),
        ("proximo_passo", "Próximo passo"),
        ("dono_proximo_passo", "Dono do próximo passo"),
    ]
    for chave, rotulo in rotulos:
        linhas += [f"## {rotulo}", "", str(reg[chave]), ""]
    return "\n".join(linhas)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada")
    ap.add_argument("--saida", default=".")
    args = ap.parse_args()
    reg = validar(json.loads(pathlib.Path(args.entrada).read_text(encoding="utf-8")))
    canonico = json.dumps(reg, ensure_ascii=False, sort_keys=True)
    reg["_proveniencia_sha256"] = hashlib.sha256(canonico.encode()).hexdigest()
    saida = pathlib.Path(args.saida); saida.mkdir(parents=True, exist_ok=True)
    nome = pathlib.Path(args.entrada).stem
    (saida / f"{nome}.md").write_text(render(reg), encoding="utf-8")
    (saida / f"{nome}.json").write_text(json.dumps(reg, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK {nome}: dossiê e registro com hash {reg['_proveniencia_sha256'][:12]}")

if __name__ == "__main__":
    main()
