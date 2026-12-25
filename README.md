# Inteligência Científica

## Uma infraestrutura para investigar o desconhecido

Estamos desenvolvendo sistemas de inteligência capazes de investigar problemas científicos e tecnológicos, explorar evidências, descobrir caminhos de investigação e reduzir incertezas antes de decisões que exigem grandes investimentos de tempo, recursos e experimentação.

A infraestrutura é desenvolvida e testada em diferentes domínios, por meio de projetos independentes. Cada projeto continua no seu repositório, com sua narrativa e seu ritmo. Este repositório é a camada-mãe: identidade, arquitetura, capacidades compartilhadas e integração. Nada aqui copia código dos projetos para fingir integração.

**Investigamos o que a ciência afirma, o que os dados sustentam e o que ainda podemos descobrir.**

## Por que isso existe

Entre formular uma hipótese e investir para testá-la existe um trabalho de investigação: o que já foi publicado, quais dados públicos decidem parte da pergunta, qual explicação rival produz a mesma assinatura, qual é o menor teste que desempata, onde a proveniência quebra. Esse trabalho pode ser ampliado com IA, com rigor nos experimentos e tradução para quem decide.

Caso fraco não vai para o laboratório. Verificamos antes da bancada. E o trabalho não termina em descartar: encontramos evidências, identificamos problemas nos próprios dados, reformulamos perguntas e abrimos caminhos novos.

## Projetos

| Projeto | Domínio | Estado | Porta |
|---|---|---|---|
| [Conjectures Observatory](projects/conjectures-observatory.md) | Conjecturas biológicas | Ativo, campo de teste principal | [Página](https://viniburilux.github.io/conjectures-observatory/) · [Repo](https://github.com/viniburilux/conjectures-observatory) |
| [Investigation Machine](projects/investigation-machine.md) | Investigação de problemas | Capacidade em desenvolvimento | [TraceFoundry](https://github.com/viniburilux/TraceFoundry) (infraestrutura pública de evidência e proveniência) |
| [Inteligência Metalúrgica](projects/intelligence-metallurgy.md) | Metalurgia e indústria | Corpus e fontes | Repositório privado em construção |
| [Inteligência Fitofarma](projects/intelligence-phytopharma.md) | Plantas medicinais e produtos terapêuticos | Domínio em construção | Repositório privado em construção |
| [Human-AI Coevolution Lab](projects/human-ai-coevolution-lab.md) | Relação humano-IA | Piloto aberto | [Página](https://viniburilux.github.io/human-ai-coevolution-lab/) · [Repo](https://github.com/viniburilux/human-ai-coevolution-lab) |
| [TerraDynamics](projects/terradynamics.md) | Território e sensoriamento remoto | Laboratório ativo | Repositório privado, resultados em tradução pública |

Novos domínios entram sem reconstruir a infraestrutura: o teste arquitetural é incorporar um projeto novo reaproveitando capacidades, não copiando o motor.

A tabela acima é a porta. O mapa inteiro, varredura dos 64 repositórios em 25/12/2026, 37 públicos nomeados com prova e 27 privados agrupados por capacidade sem exposição, está em [ECOSYSTEM.md](ECOSYSTEM.md), com catálogo legível por máquina em [catalogo-publico.json](catalogo-publico.json). Dados públicos e dinheiro, território e sensoriamento, ciência sob auditoria, humano e IA, infraestrutura e portas: o disperso já era um sistema, faltava o mapa.

## Capacidades compartilhadas

- [Investigação](capabilities/investigation/README.md): decompor afirmação em pergunta menor verificável, rival nomeado, critério prévio.
- [Evidência](capabilities/evidence/README.md): proveniência, integridade, o que o dado sustenta e o que não sustenta.
- [Descoberta de dados](capabilities/data-discovery/README.md): fontes públicas, datasets, o que dá para reanalisar antes de coletar.
- [Reprodução](capabilities/reproduction/README.md): código, hash, pacote que outra pessoa reexecuta.
- [Orquestração](capabilities/orchestration/README.md): agentes em frentes paralelas com estado compartilhado e sem duplicar trabalho.
- [Memória](capabilities/memory/README.md): continuidade entre sessões, modelos e projetos.

O mapa de onde cada capacidade já existe de verdade está em [CAPABILITIES.md](CAPABILITIES.md). A primeira integração executável em dois domínios está em [integrations/primeira-integracao.md](integrations/primeira-integracao.md), com ferramenta rodável em [tools/investigacao.py](tools/investigacao.py).

## O que isso pode viabilizar

Avaliação de evidências científicas e tecnológicas, due diligence científica, priorização de investimentos em P&D, avaliação de hipóteses e propostas, identificação de riscos antes de experimentos caros, apoio à decisão de laboratórios, instituições e organizações. São aplicações demonstradas pela natureza do trabalho nos projetos, não contratos ou validações comerciais que ainda não temos.

## Quem conduz

Vinicius Buri Lux, pesquisador independente, Salvador, Brasil. Sem vínculo universitário. Me chamam de doutor, eu não tenho diploma. O trabalho é público onde pode ser conferido: método, resultados e trilha de evidência. O motor interno, a estratégia e os parceiros ficam privados.

- Página pessoal: https://viniburilux.github.io/viniburi/
- Conjectures Observatory: https://viniburilux.github.io/conjectures-observatory/
- Preprint caso 233: https://doi.org/10.5281/zenodo.25621465

## Documentos

- [VISION.md](VISION.md): a tese.
- [ARCHITECTURE.md](ARCHITECTURE.md): como as peças se relacionam.
- [CAPABILITIES.md](CAPABILITIES.md): mapa de capacidades existentes e núcleo compartilhável.
- [roadmap/](roadmap/README.md): próximos movimentos, sem framework gigante.
