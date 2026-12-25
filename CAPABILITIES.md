# Mapa de capacidades

Onde cada capacidade já existe de verdade, onde é só desenho e o que forma o primeiro núcleo compartilhável. Sem inflar: "roda" significa executado com evidência conferível em pelo menos um projeto; "desenho" significa especificado e ainda não executado como capacidade compartilhada.

| Capacidade | Onde já roda | Evidência pública | Estado |
|---|---|---|---|
| Decompor afirmação em pergunta menor verificável, com rival nomeado e critério prévio | Conjectures Observatory | Casos públicos com rival, próximo teste e critério; tabela auditável dos 270 | Roda |
| Reanálise computacional de dado público antes de bancada | Conjectures Observatory | Reanálises publicadas, incluindo nulos informativos e correções | Roda |
| Auditoria de proveniência e integridade de dados | Conjectures Observatory, TraceFoundry | Casos em que o próprio dado contava outra história; contratos de evidência e lacuna | Roda |
| Descoberta de fontes e datasets públicos | Conjectures, TerraDynamics, Fitofarma, Metalúrgica | Datasets nomeados por caso; corpus com fontes e proveniência nos domínios | Roda por domínio |
| Pacote de reprodução com hash | Conjectures caso 233 | Preprint com DOI, código e somas de verificação públicas | Roda, padrão a replicar |
| Desenho de experimento decisivo e viável | Conjectures Observatory | Seis testes decisivos públicos com critério, orçamento e parceiro por capacidade | Roda |
| Fila de investigação com reserva anti-duplicação entre operadores | Operação Conjectures (privada) | Resultado público: casos avançando em paralelo sem duplicação | Roda, motor privado |
| Memória e continuidade entre sessões e modelos | Arquivo pessoal de investigação (privado) | Continuidade demonstrada entre projetos e modelos | Roda, privado |
| Leitura multi-modelo com divergência como dado | Conjectures, Coevolution Lab | Leituras independentes publicadas com correções de verificador | Roda em rajada |
| Corpus de domínio com fontes, dados e proveniência | Metalúrgica, Fitofarma, Biotecnológica | Descrições públicas dos domínios; corpus detalhado privado | Roda por domínio |
| Sensoriamento e embeddings de território | TerraDynamics, GhostWorks | Atlas público de trajetórias; resultados em tradução | Roda |
| Contrato único de investigação entre domínios | Esta camada-mãe | `tools/investigacao.py` rodado em conjecturas, metalurgia, território e dados públicos | Roda em quatro domínios |
| Base de dados públicos reconciliada com proveniência | Descoberta Pública | 494.446 inexigibilidades, 27 UFs, manifests com hash | Roda |
| Dinheiro territorializado em escala municipal | Dinheiro e Território | R$ 112,13 bi, 5.380 municípios, DOI público | Roda |
| Sensor territorial citável | TTI, GhostWorks Atlas | Índice nacional, raster, 887 trajetórias, preprint | Roda |
| Produto detectar, investigar, priorizar | Planet Signal | 349 territórios, consulta viva com fallback, limites declarados | Roda |
| Fronteira epistêmica e resultado negativo | Organoid Intelligence, Conjectures | Achados com limite e alegação proibida nomeada | Roda |
| Atribuição e triangulação multi-modelo | CMAF, CMOTP | Definição operacional e protocolo de replicação públicos | Roda, gate a automatizar |
| Resolução de entidade com tipo de prova | Frente dados públicos (privada) | Resultado público via radares e exploradores | Roda, motor privado |
| Validação com holdout e refutação registrada | Frente território (privada) | Método público aqui, resultado coautorado privado | Roda, padrão a herdar |
| Catálogo completo do ecossistema | Esta camada-mãe | ECOSYSTEM.md + catalogo-publico.json, 64 repos varridos | Roda |

## Primeiro núcleo compartilhável

O núcleo inicial não é um framework de agentes. É o **contrato de investigação**: toda investigação, em qualquer domínio, registra afirmação, pergunta menor verificável, explicação rival, evidência disponível, o que o dado público já decide, o que exige coleta ou infraestrutura, critério de decisão definido antes do teste, resultado com limite declarado e próximo passo com dono. Esse contrato já é a prática do Conjectures Observatory; a ferramenta em `tools/investigacao.py` o torna executável e reutilizável sem expor motor privado.

Capacidades que entram depois, uma de cada vez e só com uso real: pacote de reprodução padronizado, descoberta de fontes assistida, leitura multi-modelo registrada no estado, memória compartilhada entre domínios.

## Regra de herança

Antes de construir qualquer mecanismo novo num domínio, verificar este mapa e os projetos existentes. Reaproveitar ou adaptar, e registrar o reaproveitamento aqui. Reconstruir runtime, memória, registro ou motor de estado do zero é o erro que esta camada existe para evitar.
