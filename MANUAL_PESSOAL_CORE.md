# Manual Pessoal do Sistema

Este documento serve como guia pessoal para manter, alterar e evoluir o Core Digital Aragão.

## Princípios do projeto

1. O Core é permanente.
2. Os módulos entram como plugins.
3. Nada novo pode acoplar demais no núcleo.
4. A área pública vende a ideia.
5. A área admin controla o ecossistema.
6. A área de módulos entrega os sistemas.

## Ordem certa de evolução

### Etapa 1 — Estrutura
- manter Core bonito e estável
- manter admin separado
- manter engine de módulos confiável

### Etapa 2 — Integração
- adicionar módulos reais
- integrar menu, vitrine e permissões

### Etapa 3 — Monetização
- planos
- assinaturas
- cobrança
- bloqueio por inadimplência

### Etapa 4 — SaaS completo
- área do cliente
- multiusuário
- gestão por plano
- relatórios e métricas

## Como pensar antes de criar qualquer coisa

Sempre responder:

- isso pertence ao Core?
- isso pertence ao admin?
- isso pertence a um módulo?
- isso precisa estar no banco?
- isso pode quebrar outro módulo?

## Regra de ouro

Se a funcionalidade não for global, ela não entra no Core. Ela vira módulo.

## Quando criar um módulo novo

- criar isolado
- registrar no sistema
- ativar pelo admin
- nunca misturar lógica de um módulo em outro

## Padrão de rotas

- público: `/`, `/sobre`, `/solucoes`, `/contato`
- admin: `/login`, `/admin`, `/admin/modules`
- módulos: `/modulos/<slug>`

## Objetivo final

Transformar o Core em um ecossistema digital modular da marca, com produtos SaaS integrados e gestão centralizada.
