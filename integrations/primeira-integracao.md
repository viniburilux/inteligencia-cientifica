# Primeira integração executável

Objetivo: a mesma capacidade investigar problemas em dois domínios diferentes, com o mesmo contrato, sem migrar código e sem expor motor privado.

## O contrato

Toda investigação registra: domínio, título, afirmação, pergunta menor verificável, explicação rival, evidência disponível, o que o dado público já decide, o que exige coleta ou infraestrutura, critério definido antes do teste, resultado, limite, consequência, próximo passo e dono. A ferramenta `tools/investigacao.py` valida os campos, gera o dossiê em Markdown e o registro em JSON com hash SHA-256 de proveniência.

## Domínio 1: Conjectures Observatory (executado)

`examples/conjectures-229.json` registra um caso real e público: contigs rotulados como genes de rã eram DNA humano. Rodar:

```bash
python3 tools/investigacao.py examples/conjectures-229.json --saida examples/saida
```

## Domínio 2: Inteligência Metalúrgica (formato pronto, caso real a escolher)

`examples/metalurgica-exemplo.json` demonstra o mesmo contrato no domínio metalúrgico, honestamente marcado como exemplo sem resultado inventado. O passo que fecha a integração é escolher a primeira afirmação real do corpus metalúrgico, preencher o registro e rodar o ciclo: fontes públicas primeiro, rival nomeado, critério prévio, só então ensaio com parceiro se o dado público não decidir.

## Critério de sucesso da integração

1. Um registro real completo em cada domínio, gerado pela mesma ferramenta.
2. Nenhum código migrado dos projetos; cada domínio segue no seu repositório.
3. Nenhum motor privado, estratégia ou parceiro exposto.
4. O segundo domínio reaproveita o contrato sem alterar a ferramenta. Se precisar alterar, a alteração volta para cá como evolução do núcleo, registrada em CAPABILITIES.md.

Depois disso, o próximo domínio (fitofarma ou território) entra pelo mesmo caminho, e o núcleo compartilhável cresce por uso, não por diagrama.
