# Frontend

Frontend Angular do PDV Distribuidora de Bebidas.

Este app deve ser responsivo, rápido para operação de caixa e integrado apenas
ao backend FastAPI. O fluxo de autenticação do projeto é sempre:

```text
Angular -> FastAPI -> Keycloak
```

O frontend nunca deve chamar Keycloak diretamente, não deve armazenar tokens
sensíveis em `localStorage` e não deve conter autorização sensível como fonte da
verdade. Permissões podem orientar a interface, mas toda validação real acontece
no backend.

## Stack

- Angular 21
- Standalone components por padrão
- SCSS
- Vitest para testes unitários

## Organização

- `src/app/core/`: autenticação via backend, guards, interceptors, services globais e layout.
- `src/app/shared/`: componentes, pipes, diretivas e modelos reutilizáveis.
- `src/app/modules/`: features de negócio do PDV.
- `src/app/app.routes.ts`: rotas da aplicação, preferencialmente com lazy loading.
- `src/app/app.config.ts`: providers globais da aplicação.

## Comandos

```bash
npm start
npm run start:host
npm run build
npm test
```

Não há script de lint configurado nesta etapa.
