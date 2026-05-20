# AGENTS.md — PDV Distribuidora de Bebidas

Este arquivo contém as instruções do repositório para Codex, VS Code e demais agentes de desenvolvimento.

## 1. Contexto do produto

Este projeto é um sistema PDV local-first para uma distribuidora de bebidas.

A V1 deve atender uma operação real com:

- venda rápida no balcão;
- retirada no local;
- delivery simples;
- venda via WhatsApp registrada manualmente;
- controle de caixa;
- pagamentos manuais;
- produtos e estoque;
- clientes;
- vasilhame Coca-Cola retornável;
- impressão térmica;
- usuários, cargos e permissões;
- auditoria;
- backup local;
- FiscalProvider mockado;
- preparação futura para sincronização central, SaaS, multiempresa e multifilial.

A aplicação deve funcionar sem internet, desde que o servidor local e a rede local estejam funcionando.

## 2. Stack definida

### Backend

- Python
- FastAPI
- SQLAlchemy
- Alembic
- Pydantic
- Pytest
- PostgreSQL
- Integração com Keycloak feita pelo backend
- FiscalProvider plugável
- Impressão desacoplada da venda

### Frontend

- Angular
- Interface web responsiva
- Acesso via navegador no computador do caixa, notebook, tablet ou celular

### Infraestrutura local

- Docker Compose em `docker/docker-compose.yml`
- `.env` em `docker/.env`
- Nginx como proxy reverso
- PostgreSQL local
- Keycloak local
- Backend FastAPI
- Frontend Angular

## 3. Regras obrigatórias de arquitetura

1. O backend FastAPI é a fonte da verdade.
2. O frontend Angular nunca acessa Keycloak diretamente.
3. O fluxo de autenticação é sempre: `Angular -> FastAPI -> Keycloak`.
4. Toda autorização real acontece no backend.
5. O frontend pode esconder botões por permissão, mas isso nunca substitui autorização no backend.
6. Toda ação sensível deve gerar auditoria.
7. Impressão deve ser desacoplada da venda.
8. Fiscal deve ser plugável e começar mockado.
9. Emissão fiscal real, TEF e Pix automático ficam fora da V1 inicial.
10. O sistema deve ser local-first.
11. Tabelas principais devem prever UUID, `company_id`, `branch_id`, `created_at`, `updated_at` e, quando fizer sentido, `deleted_at`.
12. A sincronização futura deve ser preparada sem adicionar complexidade desnecessária à V1.
13. Multi-caixa e multi-filial devem ser considerados na modelagem, mas não precisam estar ativos na primeira operação.

## 4. Estrutura esperada do repositório

```text
.
├── AGENTS.md
├── README.md
├── backend/
├── frontend/
├── docker/
│   ├── docker-compose.yml
│   ├── docker-compose.debug.yml
│   ├── .env
│   ├── nginx/
│   ├── postgres/
│   └── keycloak/
├── specs/
├── Tasks/
├── docs/
│   └── codex/
├── .codex/
│   ├── config.toml
│   └── agents/
├── .agents/
│   └── skills/
└── .vscode/
```

## 5. Estrutura esperada do backend

```text
backend/
  app/
    main.py

    core/
      config.py
      database.py
      security.py
      keycloak.py
      permissions.py
      audit.py
      exceptions.py

    modules/
      auth/
      users/
      roles/
      products/
      inventory/
      cash_register/
      sales/
      payments/
      delivery/
      customers/
      containers/
      printing/
      fiscal/
      settings/
      backup/
      sync/
      reports/

    migrations/
    tests/
```

Cada módulo deve seguir, quando aplicável:

```text
router.py
service.py
repository.py
schemas.py
models.py
```

Regras:

- `router.py`: HTTP, dependências, status codes e DTOs.
- `service.py`: regra de negócio.
- `repository.py`: persistência.
- `schemas.py`: Pydantic.
- `models.py`: SQLAlchemy.
- `tests/`: testes do módulo.

Não coloque regra de negócio em router.

## 6. Estrutura esperada do frontend

```text
frontend/
  src/
    app/
      core/
        auth/
        guards/
        interceptors/
        services/
        layout/

      shared/
        components/
        pipes/
        directives/
        models/

      modules/
        login/
        dashboard/
        pdv/
        products/
        inventory/
        cash-register/
        sales/
        delivery/
        customers/
        containers/
        users/
        roles/
        settings/
        reports/

      app.routes.ts
      app.config.ts
```

Regras:

- `core`: serviços globais, autenticação, guards, interceptors e layout.
- `shared`: componentes reutilizáveis e modelos compartilhados.
- `modules`: telas e features de negócio.
- O frontend não deve conter regra de autorização sensível.
- Erros 401 e 403 devem ser tratados de forma explícita.
- Telas do PDV devem priorizar velocidade de operação.

## 7. Ordem recomendada de desenvolvimento

1. Estrutura do repositório
2. Docker Compose local com PostgreSQL, Keycloak, backend, frontend e Nginx
3. Backend FastAPI base
4. Frontend Angular base
5. Login via backend usando Keycloak
6. Usuários, cargos e permissões
7. Produtos
8. Estoque
9. Caixa
10. PDV/venda
11. Pagamentos manuais
12. Impressão mockada
13. Impressão térmica real
14. Delivery
15. Clientes
16. Vasilhame Coca-Cola
17. FiscalProvider mockado
18. Backup local
19. Sync queue preparada
20. Relatórios básicos

## 8. Docker e VS Code

O Compose principal deve ficar em:

```text
docker/docker-compose.yml
```

O arquivo de ambiente deve ficar em:

```text
docker/.env
```

Deve existir opção de debug:

```text
docker/docker-compose.debug.yml
```

O backend deve permitir attach do VS Code via debugpy quando estiver em modo debug.

As variáveis de ambiente devem estar explícitas nos serviços do Compose, mesmo quando vierem de `docker/.env`.

## 9. Testes e validação

Sempre que alterar código:

### Backend

Tente rodar, conforme existir no projeto:

```bash
cd backend
pytest
ruff check .
ruff format --check .
mypy app
alembic current
```

### Frontend

Tente rodar, conforme existir no projeto:

```bash
cd frontend
npm test
npm run lint
npm run build
```

### Docker

Tente rodar, conforme existir:

```bash
docker compose -f docker/docker-compose.yml config
docker compose -f docker/docker-compose.yml up --build
```

## 10. Como o Codex deve trabalhar

Para qualquer task relevante:

1. Ler este `AGENTS.md`.
2. Ler `docs/codex/workflow.md`.
3. Ler a spec relacionada em `specs/`.
4. Ler a task relacionada em `Tasks/`.
5. Planejar antes de codar.
6. Listar arquivos que serão alterados.
7. Implementar em mudanças pequenas.
8. Atualizar ou criar testes.
9. Rodar verificações disponíveis.
10. Revisar o próprio diff.
11. Explicar o que foi feito, arquivos alterados, testes executados e pendências.

## 11. Definição de pronto

Uma task só está pronta quando:

- cumpre os critérios de aceite;
- respeita a arquitetura do projeto;
- não implementa escopo de V2 indevidamente;
- possui testes quando aplicável;
- não quebra comandos existentes;
- possui diff revisado;
- não introduz secrets;
- não coloca autenticação/autorização sensível no frontend.

## 12. Fora de escopo da V1 inicial

Não implementar agora:

- TEF integrado;
- Pix automático;
- emissão fiscal real;
- gateway fiscal real;
- app do entregador;
- SaaS completo;
- multi-filial operacional;
- comanda;
- orçamento;
- fiado/crediário completo;
- BI avançado.

Esses itens podem ser preparados arquiteturalmente, mas não devem bloquear a entrega local-first.

## 13. Quando houver dúvida

Priorize:

1. Segurança da operação.
2. Integridade dos dados.
3. Funcionamento offline/local-first.
4. Simplicidade da V1.
5. Modularidade.
6. Preparação futura para SaaS/multiempresa.

## 14. Regras modernas para Angular

Estas regras complementam as regras do projeto PDV e devem orientar o Codex ao trabalhar no frontend.

### 14.1 Versão e estilo moderno

- Priorize Angular moderno.
- Use componentes standalone.
- Não adicione `standalone: true` em decorators quando o projeto estiver em Angular 20+; standalone é o padrão.
- Use `ChangeDetectionStrategy.OnPush` em componentes novos.
- Use `signals` para estado local de componentes.
- Use `computed()` para estado derivado.
- Use `set()` ou `update()` em signals; não use `mutate()`.
- Use `input()` e `output()` em componentes novos, em vez de `@Input()` e `@Output()`, salvo quando o padrão existente do arquivo pedir consistência.
- Use `inject()` em vez de injeção por construtor em serviços, guards, interceptors e componentes novos.
- Use Reactive Forms para formulários de negócio.
- Use lazy loading em rotas de módulos/features.

### 14.2 Templates

- Use control flow moderno: `@if`, `@for`, `@switch`.
- Evite `*ngIf`, `*ngFor` e `*ngSwitch` em código novo.
- Mantenha templates simples.
- Mova lógica complexa para o TypeScript, preferencialmente com `computed()`.
- Use `async` pipe quando lidar com Observables no template.
- Não use `ngClass`; prefira bindings de `class`.
- Não use `ngStyle`; prefira bindings de `style`.
- Não assuma globais como `new Date()` diretamente no template.

### 14.3 Componentes

- Componentes devem ser pequenos e focados em uma responsabilidade.
- Para componentes pequenos, templates inline são aceitáveis.
- Para telas maiores do PDV, prefira arquivos separados:
  - `feature-name.ts`
  - `feature-name.html`
  - `feature-name.css` ou `feature-name.scss`
  - `feature-name.spec.ts`
- Use nomes de arquivos em kebab-case.
- Arquivos de teste devem terminar com `.spec.ts`.
- Evite arquivos genéricos como `utils.ts`, `helpers.ts` e `common.ts` quando o conceito puder ter nome claro.
- Agrupe arquivos relacionados no mesmo diretório da feature.

### 14.4 Organização do frontend do PDV

O frontend deve continuar organizado assim:

```text
frontend/
  src/
    app/
      core/
        auth/
        guards/
        interceptors/
        services/
        layout/

      shared/
        components/
        pipes/
        directives/
        models/

      modules/
        login/
        dashboard/
        pdv/
        products/
        inventory/
        cash-register/
        sales/
        delivery/
        customers/
        containers/
        users/
        roles/
        settings/
        reports/
```

A regra do projeto prevalece sobre a recomendação genérica de evitar pastas por tipo. Neste PDV, `core`, `shared` e `modules` são usados como fronteiras arquiteturais. Dentro de cada feature em `modules`, prefira organizar por feature/subfeature.

### 14.5 Segurança no Angular

- O frontend não acessa Keycloak diretamente.
- O frontend chama somente o backend FastAPI.
- Não salve tokens sensíveis em `localStorage`.
- Prefira sessão/cookie HTTP-only gerenciado pelo backend quando a spec permitir.
- Não use `innerHTML` com dados do usuário sem necessidade clara.
- Evite `DomSanitizer.bypassSecurityTrust...`; se for inevitável, documente o motivo e revise segurança.
- Não concatene strings para criar templates Angular.
- Não coloque secrets em `environment.ts`.
- Nunca coloque chaves de API no bundle do Angular.

### 14.6 Acessibilidade e operação de caixa

- Telas do PDV devem ser rápidas, legíveis e operáveis com teclado.
- Botões críticos devem ter texto claro.
- Estados de loading, vazio e erro devem ser explícitos.
- Modais de autorização de supervisor devem controlar foco corretamente.
- Inputs de venda devem ser fáceis de usar no balcão.
- A interface deve funcionar bem em desktop e celular.

### 14.7 Quando o Codex mexer no Angular

Antes de alterar frontend, o Codex deve verificar:

1. Versão do Angular no `package.json`.
2. Estrutura real do projeto em `frontend/src/app`.
3. Scripts disponíveis em `frontend/package.json`.
4. Se o projeto usa CSS, SCSS, Angular Material, Tailwind ou outro padrão.
5. Se já existe padrão local para componentes, services e rotas.
6. Se a mudança exige atualização de testes.
7. Se a mudança exige ajuste em guards/interceptors.
