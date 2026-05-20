# Angular + Codex — Regras do frontend do PDV

Este documento orienta o Codex ao trabalhar no frontend Angular do PDV.

Fonte principal de referência: documentação oficial em `https://angular.dev/ai`.

## 1. Princípios do projeto

O frontend Angular do PDV deve ser:

- responsivo;
- rápido para operação de caixa;
- seguro;
- simples de manter;
- local-first;
- integrado apenas ao backend FastAPI;
- preparado para permissões, auditoria e evolução futura.

Regra principal:

```text
Angular -> FastAPI -> Keycloak
```

O Angular não deve chamar Keycloak diretamente.

## 2. Angular moderno

Use estes padrões para código novo:

- standalone components;
- `ChangeDetectionStrategy.OnPush`;
- `signals` para estado local;
- `computed()` para estado derivado;
- `set()` e `update()` para alterar signals;
- `input()` e `output()` para entradas e saídas;
- `inject()` para dependências;
- Reactive Forms;
- lazy loading em rotas de feature;
- control flow moderno: `@if`, `@for`, `@switch`.

Evite em código novo:

- `NgModule` para features novas;
- `*ngIf`, `*ngFor`, `*ngSwitch`;
- `ngClass`;
- `ngStyle`;
- `@HostBinding`;
- `@HostListener`;
- `@Input()` e `@Output()` quando `input()` e `output()` forem adequados;
- injeção por construtor;
- `any`;
- `mutate()` em signals.

## 3. Observação sobre `standalone: true`

Em Angular 20+, componentes são standalone por padrão.

Portanto, evite em Angular 20+:

```ts
@Component({
  standalone: true
})
```

Use somente se a versão real do projeto exigir ou se o padrão existente do arquivo pedir compatibilidade.

## 4. Estrutura do frontend

A estrutura macro do projeto é:

```text
frontend/src/app/
  core/
  shared/
  modules/
```

### core

Use para:

- auth;
- guards;
- interceptors;
- services globais;
- layout;
- configuração de API;
- tratamento global de erro.

### shared

Use para:

- componentes reutilizáveis;
- pipes;
- diretivas;
- modelos compartilhados;
- utilitários de UI.

### modules

Use para features de negócio:

- login;
- dashboard;
- pdv;
- products;
- inventory;
- cash-register;
- sales;
- delivery;
- customers;
- containers;
- users;
- roles;
- settings;
- reports.

Dentro de cada feature, agrupe por subfeature e mantenha arquivos relacionados juntos.

## 5. Nomenclatura

- Arquivos em kebab-case.
- Testes com `.spec.ts`.
- Nome do arquivo deve refletir o conceito principal.
- Evite nomes genéricos como `helpers.ts`, `utils.ts`, `common.ts`.
- Componentes, services e modelos devem ter nomes claros.

Exemplo:

```text
product-list.ts
product-list.html
product-list.scss
product-list.spec.ts
product-list.service.ts
product-list.models.ts
```

## 6. Templates

Templates devem ser simples.

Prefira:

```html
@if (isLoading()) {
  <app-loading-state />
} @else if (error()) {
  <app-error-state [message]="error()" />
} @else {
  <app-product-list [products]="products()" />
}
```

Evite lógica complexa no HTML. Mova regra para `computed()` ou método com nome claro.

## 7. Estado

Use signals para estado local de tela.

Para dados vindos de APIs, escolha a abordagem mais consistente com o projeto:

- Observable + async pipe;
- signal com `toSignal`;
- signal atualizado por service;
- resource quando a versão/padrão do projeto suportar.

Não misture padrões sem necessidade.

## 8. Services HTTP

Services devem:

- chamar apenas `/api/...`;
- não conhecer Keycloak;
- não armazenar tokens sensíveis;
- usar interfaces/types para requests/responses;
- evitar `any`;
- expor métodos com nomes de negócio claros.

Exemplo conceitual:

```ts
@Injectable({ providedIn: 'root' })
export class ProductsApi {
  private readonly http = inject(HttpClient);

  listProducts(): Observable<Product[]> {
    return this.http.get<Product[]>('/api/products');
  }
}
```

## 9. Guards e permissões

Guards podem proteger rotas visualmente, mas a autorização real é no backend.

O frontend pode:

- bloquear navegação para UX;
- esconder menus;
- mostrar mensagem de acesso negado;
- pedir autorização de supervisor quando a API retornar 403 com fluxo apropriado.

O frontend não pode:

- considerar uma ação segura apenas porque o botão está oculto;
- armazenar permissões como única fonte da verdade;
- executar ação sensível sem validação do backend.

## 10. Formulários

Use Reactive Forms para:

- login;
- cadastro de produtos;
- estoque;
- caixa;
- delivery;
- clientes;
- usuários;
- roles;
- configurações.

Boas práticas:

- validações claras;
- mensagens de erro próximas ao campo;
- submit desabilitado quando inválido ou carregando;
- foco no primeiro campo inválido quando possível;
- tipos explícitos para forms quando viável.

## 11. Acessibilidade e operação de caixa

O PDV precisa ser rápido no balcão.

Priorize:

- botões grandes e claros;
- navegação por teclado;
- foco visível;
- labels corretos;
- contraste adequado;
- mensagens de erro simples;
- estados de loading/empty/error;
- modal de autorização de supervisor com foco controlado.

## 12. Segurança

Não faça:

- chamada direta para Keycloak;
- secrets em `environment.ts`;
- token sensível em `localStorage`;
- `innerHTML` com conteúdo de usuário;
- `DomSanitizer.bypassSecurityTrust...` sem justificativa;
- templates montados por concatenação de strings.

O backend deve ser responsável por:

- login;
- sessão;
- permissões;
- refresh;
- logout real;
- auditoria.

## 13. Testes

Crie testes para:

- components com lógica;
- services HTTP;
- guards;
- interceptors;
- forms com validações importantes;
- pipes e directives;
- fluxos de erro 401/403.

Comandos esperados, conforme existirem:

```bash
cd frontend
npm test
npm run lint
npm run build
```

## 14. Quando usar Angular CLI MCP

Se disponível no VS Code, use o Angular CLI MCP para:

- consultar boas práticas;
- buscar exemplos oficiais;
- listar projetos do workspace;
- apoiar geração CLI;
- validar modernização.

Por padrão, este kit configura MCP em modo read-only.
