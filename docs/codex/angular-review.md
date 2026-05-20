# Angular Code Review — PDV Distribuidora

Use este checklist para revisar alterações Angular.

## 1. Segurança do projeto

- [ ] Angular não chama Keycloak diretamente.
- [ ] Angular chama somente FastAPI.
- [ ] Não há segredo em `environment.ts`.
- [ ] Não há token sensível em `localStorage`.
- [ ] 401 e 403 são tratados.
- [ ] Permissões visuais não substituem autorização no backend.
- [ ] Não há uso perigoso de `innerHTML`.
- [ ] Não há `DomSanitizer.bypassSecurityTrust...` sem justificativa.
- [ ] Não há templates montados por concatenação.

## 2. Angular moderno

- [ ] Código novo usa standalone components.
- [ ] Em Angular 20+, não adiciona `standalone: true`.
- [ ] Componentes novos usam `ChangeDetectionStrategy.OnPush`.
- [ ] Estado local usa signals.
- [ ] Estado derivado usa `computed()`.
- [ ] Signals usam `set()` ou `update()`, não `mutate()`.
- [ ] Dependências usam `inject()`.
- [ ] Componentes usam `input()` e `output()` quando adequado.
- [ ] Formulários de negócio usam Reactive Forms.
- [ ] Rotas de feature usam lazy loading.
- [ ] Templates usam `@if`, `@for`, `@switch`.

## 3. Templates

- [ ] Template é simples.
- [ ] Não há lógica complexa no HTML.
- [ ] Não há `ngClass` em código novo.
- [ ] Não há `ngStyle` em código novo.
- [ ] Observables no template usam `async` pipe quando aplicável.
- [ ] Não há `new Date()` ou globais assumidos no template.

## 4. Organização

- [ ] Arquivos estão em `core`, `shared` ou `modules` corretamente.
- [ ] A feature está dentro de `modules/<feature>`.
- [ ] Arquivos relacionados estão juntos.
- [ ] Nomes estão em kebab-case.
- [ ] Testes usam `.spec.ts`.
- [ ] Não foram criados arquivos genéricos sem necessidade.

## 5. UX do PDV

- [ ] Fluxo de caixa continua rápido.
- [ ] Componentes importantes funcionam com teclado.
- [ ] Botões críticos são claros.
- [ ] Estados de loading, erro e vazio existem.
- [ ] Modais controlam foco.
- [ ] Mensagens de erro são úteis para operador.

## 6. Integração com backend

- [ ] Services usam `/api/...`.
- [ ] DTOs estão tipados.
- [ ] Não há `any` desnecessário.
- [ ] Erros HTTP são tratados.
- [ ] A UI não inventa regra de negócio que pertence ao backend.

## 7. Testes

- [ ] Componentes com comportamento têm teste.
- [ ] Services HTTP têm teste com mock.
- [ ] Guards/interceptors alterados têm teste.
- [ ] Forms com validação de negócio têm teste.
- [ ] Build/lint/test foram executados quando disponíveis.

## 8. Classificação

### Crítico

- Angular chama Keycloak.
- Token sensível em localStorage.
- Secret em environment.
- Ação sensível liberada só por regra frontend.
- XSS potencial por HTML não confiável.
- Build quebrado.

### Importante

- Falta teste em regra relevante.
- Componente grande demais.
- Template com lógica complexa.
- Service duplicando lógica.
- Uso de padrão antigo sem motivo.

### Sugestão

- Melhorar nome.
- Dividir componente.
- Melhorar estado de loading/erro.
- Melhorar acessibilidade.
