---
name: angular-api-integration
description: Implementa integração Angular com a API FastAPI do PDV sem expor Keycloak ou regras sensíveis no frontend.
---

# Skill: Angular API Integration

Use esta skill para criar ou alterar services, interceptors, guards e chamadas HTTP.

## Regras do PDV

- Angular chama apenas o FastAPI.
- Angular nunca chama Keycloak.
- Backend gerencia login, sessão, refresh e validação.
- Frontend não decide autorização sensível.
- Não salve token sensível em localStorage.
- Trate 401 e 403 de forma clara.

## Services

- Services devem ter responsabilidade única.
- Use `providedIn: 'root'` para singletons globais.
- Use `inject(HttpClient)`.
- Modele DTOs/responses com interfaces ou types.
- Evite `any`; use `unknown` quando o tipo for incerto.
- Centralize base URL/configuração em local apropriado.
- Não duplique lógica de erro em cada componente se puder usar interceptor/helper.

## Interceptors

- Use interceptors para credenciais, headers e tratamento comum.
- Não coloque regra de negócio pesada em interceptor.
- Não trate 403 como logout automático sem regra clara.
- Preserve mensagens úteis para o operador.

## Testes

- Teste services com mock HTTP.
- Teste guards/interceptors quando alterados.
