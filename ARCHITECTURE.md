# Arquitetura

A Inteligência Científica não é um monorepo nem um framework de agentes. É uma camada de identidade, arquitetura e integração sobre projetos que continuam autônomos nos seus repositórios.

```text
INTELIGÊNCIA CIENTÍFICA
Infraestrutura de investigação, descoberta e redução de incerteza

Núcleo de capacidades compartilhadas
investigação · evidência · descoberta de dados · reprodução · orquestração · memória

Aplicações por domínio (repositórios próprios, ritmo próprio)
├── Conjectures Observatory .... conjecturas biológicas, campo de teste principal
├── Investigation Machine ...... máquina de investigação de problemas
├── Inteligência Metalúrgica ... metalurgia e indústria
├── Inteligência Fitofarma ..... plantas medicinais e produtos terapêuticos
├── Human-AI Coevolution Lab ... relação humano-IA
├── TerraDynamics .............. território e sensoriamento remoto
└── Novos domínios ............. entram reaproveitando capacidades
```

## As três camadas

**Camada-mãe (este repositório).** Identidade, tese, mapa de capacidades, contratos de integração e registro de quais mecanismos já foram reaproveitados entre domínios. Não contém código dos projetos nem estado operacional privado.

**Capacidades.** Mecanismos que aparecem em mais de um projeto e podem ser compartilhados: decomposição de afirmação, rival e critério prévio, auditoria de proveniência, descoberta de datasets públicos, pacote de reprodução com hash, fila com reserva anti-duplicação, memória com continuidade. Cada capacidade tem página própria em `capabilities/` dizendo onde já roda, onde é só desenho e qual é o contrato mínimo para um domínio novo usá-la.

**Aplicações.** Cada domínio mantém repositório, dados, narrativa e parceiros próprios. Um projeto novo entra descrevendo seu problema no formato de investigação compartilhado e reaproveitando capacidades existentes. Se precisar reconstruir tudo dentro da camada-mãe, a arquitetura falhou no teste.

## Fronteira público/privado

Público: método em termos genéricos, resultados, evidência, proveniência, limitações, correções. Privado: motor de orquestração, scoring e fronteira de priorização, estado interno, estratégia comercial, parceiros abordados e textos de abordagem. A camada-mãe só referencia o que já é público ou descrição de capacidade sem receita interna.

## Como a integração acontece de verdade

Não por diagrama. Por uso: escolher um problema de um domínio, acionar as capacidades compartilhadas, produzir uma investigação completa com evidência conferível, depois repetir em outro domínio com o mesmo contrato. A primeira integração está especificada e rodável em [integrations/primeira-integracao.md](integrations/primeira-integracao.md).

## O que deliberadamente não fazemos

- Migrar código dos projetos para cá.
- Renomear projetos existentes ou interromper trabalho em andamento.
- Construir runtime, memória, registro ou motor de estado novos antes de verificar o que já existe.
- Prometer que todos os projetos já compartilham o mesmo motor. Eles pertencem à mesma iniciativa; o compartilhamento é construído caso a caso, com registro.
