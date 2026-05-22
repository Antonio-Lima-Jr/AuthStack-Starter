# Spec 04 — Frontend Angular Base

# Contexto geral do projeto

Projeto: **PDV Distribuidora de Bebidas**

Este projeto será um sistema PDV local-first para uma distribuidora de bebidas.

Stack definida:

- **Proxy reverso:** Nginx
- **Frontend:** Angular
- **Backend local:** Python + FastAPI
- **Banco local:** PostgreSQL
- **Autenticação/autorização:** Keycloak local
- **Execução local:** Docker Compose
- **Modo de acesso:** navegador na rede local
- **Fluxo de autenticação:** Angular -> FastAPI -> Keycloak

Premissas importantes:

- O sistema deve funcionar sem internet, desde que o servidor local e a rede local estejam funcionando.
- O frontend nunca deve se comunicar diretamente com o Keycloak.
- O backend é a fonte da verdade para regras de negócio e autorização.
- Toda ação sensível deve ser validada no backend.
- Nginx será usado como proxy reverso local.
- O acesso final desejado será algo como `http://servidor-local`.
- Em desenvolvimento, o Docker Compose ficará dentro da pasta `docker/`.
- O arquivo `.env` real ficará dentro da pasta `docker/`.
- O arquivo `docker/.env` não deve ser versionado.
- O arquivo `docker/.env.example` deve ser versionado.
- Cada serviço no Compose deve declarar explicitamente suas variáveis em `environment`.
- O projeto deve permitir execução normal com `docker compose up --build`.
- O projeto deve permitir debug do backend no container usando VS Code e `debugpy`.

## 1. Objetivo

Implementar a base inicial do frontend Angular.

Esta etapa deve criar um projeto Angular funcional, responsivo, organizado em `core`, `shared` e `modules`, com rotas iniciais, layout base e integração inicial com o backend via Nginx.

Ainda não deve implementar login real, permissões reais, telas completas de PDV ou regras de negócio.

---

## 2. Escopo

Implementar:

- projeto Angular base dentro de `frontend/`;
- estrutura de pastas definida;
- rotas iniciais;
- layout inicial;
- tela placeholder de login;
- tela placeholder de dashboard;
- serviço base para comunicação com backend;
- interceptor HTTP inicial;
- environment/configuração de URL de API;
- Dockerfile funcional para desenvolvimento;
- suporte a execução via Docker Compose;
- teste básico do frontend, se a estrutura do Angular permitir.

---

## 3. Estrutura esperada

```text
frontend/
  README.md
  package.json
  angular.json
  tsconfig.json
  tsconfig.app.json
  tsconfig.spec.json
  src/
    main.ts
    index.html
    styles.scss
    app/
      core/
        auth/
          auth.service.ts
        guards/
          auth.guard.ts
        interceptors/
          auth.interceptor.ts
        services/
          api.service.ts
        layout/
          main-layout.component.ts
          main-layout.component.html
          main-layout.component.scss
      shared/
        components/
          page-header/
            page-header.component.ts
            page-header.component.html
            page-header.component.scss
        pipes/
        directives/
        models/
      modules/
        login/
          login.component.ts
          login.component.html
          login.component.scss
        dashboard/
          dashboard.component.ts
          dashboard.component.html
          dashboard.component.scss
        pdv/
        products/
        inventory/
        cash-register/
        sales/
        payments/
        delivery/
        customers/
        containers/
        users/
        roles/
        settings/
        reports/
      app.routes.ts
      app.config.ts
      app.component.ts
      app.component.html
      app.component.scss
```

---

## 4. Rotas iniciais

Arquivo:

```text
frontend/src/app/app.routes.ts
```

```typescript
import { Routes } from '@angular/router';

import { LoginComponent } from './modules/login/login.component';
import { DashboardComponent } from './modules/dashboard/dashboard.component';

export const routes: Routes = [
  {
    path: 'login',
    component: LoginComponent,
  },
  {
    path: '',
    component: DashboardComponent,
  },
  {
    path: '**',
    redirectTo: '',
  },
];
```

---

## 5. Configuração da aplicação

Arquivo:

```text
frontend/src/app/app.config.ts
```

```typescript
import { ApplicationConfig } from '@angular/core';
import { provideRouter } from '@angular/router';
import { provideHttpClient, withInterceptors } from '@angular/common/http';

import { routes } from './app.routes';
import { authInterceptor } from './core/interceptors/auth.interceptor';

export const appConfig: ApplicationConfig = {
  providers: [
    provideRouter(routes),
    provideHttpClient(withInterceptors([authInterceptor])),
  ],
};
```

---

## 6. Serviço base de API

Arquivo:

```text
frontend/src/app/core/services/api.service.ts
```

```typescript
import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private readonly baseUrl = '/api';

  constructor(private readonly http: HttpClient) {}

  getHealth(): Observable<{ status: string }> {
    return this.http.get<{ status: string }>(`${this.baseUrl}/health`);
  }

  getInfo(): Observable<Record<string, string>> {
    return this.http.get<Record<string, string>>(`${this.baseUrl}/info`);
  }
}
```

---

## 7. Interceptor HTTP inicial

Arquivo:

```text
frontend/src/app/core/interceptors/auth.interceptor.ts
```

```typescript
import { HttpInterceptorFn } from '@angular/common/http';

export const authInterceptor: HttpInterceptorFn = (request, next) => {
  const clonedRequest = request.clone({
    withCredentials: true,
  });

  return next(clonedRequest);
};
```

---

## 8. Auth service placeholder

Arquivo:

```text
frontend/src/app/core/auth/auth.service.ts
```

```typescript
import { Injectable } from '@angular/core';

@Injectable({ providedIn: 'root' })
export class AuthService {
  isAuthenticated(): boolean {
    return false;
  }

  login(): void {
    throw new Error('TODO: implementar login via backend');
  }

  logout(): void {
    throw new Error('TODO: implementar logout via backend');
  }
}
```

---

## 9. Regras importantes

1. O frontend deve chamar o backend usando `/api`.
2. O frontend não deve chamar `/auth` nem Keycloak diretamente.
3. O frontend pode esconder menus futuramente, mas autorização real sempre será do backend.
4. A base deve ser responsiva.
5. As telas podem ser simples nesta etapa.
6. Não implementar regras de negócio.
7. Não implementar login real ainda.
8. Não implementar integração real com permissões ainda.

---

## 10. Conceito de pronto

Esta spec estará pronta quando:

- projeto Angular existir e compilar;
- frontend rodar no container;
- `http://localhost` abrir o frontend via Nginx;
- rotas `/login` e `/` funcionarem;
- existir `ApiService` apontando para `/api`;
- existir interceptor inicial;
- existir AuthService placeholder;
- estrutura `core`, `shared` e `modules` estiver criada;
- dashboard placeholder existir;
- login placeholder existir;
- frontend não chamar Keycloak diretamente;
- README do frontend explicar como rodar;
- a próxima etapa, login via backend usando Keycloak, puder ser iniciada sem reestruturação.
