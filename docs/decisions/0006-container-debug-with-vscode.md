# 0006 — Debug Em Container Com VS Code

## Status

Aceita.

## Decisão

O backend deve permitir debug em container com VS Code usando attach via
`debugpy`.

## Consequências

- O modo debug deve ficar separado da execução normal.
- A porta `5678` deve ser prevista para attach.
- Deve haver path mapping entre `backend/` local e o caminho do backend no
  container.
