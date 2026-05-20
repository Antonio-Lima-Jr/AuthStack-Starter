# Scripts

Scripts auxiliares para desenvolvimento local, banco e backup do PDV.

Todos os scripts devem ser executados a partir da raiz do repositório ou por
caminho relativo. Os scripts de desenvolvimento entram na pasta `docker/` antes
de chamar Docker Compose.

## Desenvolvimento

- `scripts/dev/start.sh`: sobe o ambiente local com build.
- `scripts/dev/start-debug.sh`: sobe o ambiente com override de debug quando existir.
- `scripts/dev/stop.sh`: para o ambiente local.
- `scripts/dev/logs.sh`: acompanha logs dos serviços.
- `scripts/dev/reset-local.sh`: reinicia volumes locais com confirmação explícita.

## Banco

- `scripts/db/migrate.sh`: placeholder para migrations Alembic no backend.
- `scripts/db/seed.sh`: placeholder para seed inicial.

## Backup

- `scripts/backup/backup-local.sh`: placeholder para backup local.
- `scripts/backup/restore-local.sh`: placeholder para restore local.
