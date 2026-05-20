# 0002 — Local-First

## Status

Aceita.

## Decisão

A V1 do PDV será local-first. A operação deve funcionar sem internet quando o
servidor local, a rede local e os serviços locais estiverem disponíveis.

## Consequências

- PostgreSQL local é o banco operacional da V1.
- Integrações externas não podem ser dependência crítica para vender.
- Sincronização futura deve ser preparada, mas não implementada como SaaS na V1.
