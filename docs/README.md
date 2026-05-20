# Projeto: PDV para Distribuidora de Bebidas

## 1. Visão geral

Este projeto tem como objetivo desenvolver um sistema PDV para uma distribuidora de bebidas localizada no Distrito Federal. A primeira versão será criada para uso interno em uma distribuidora familiar, mas a arquitetura já deve ser pensada para permitir evolução futura para um produto comercial/SaaS voltado a outros comércios da cidade.

A V1 será um sistema web responsivo, acessado pelo navegador em computadores e celulares conectados à mesma rede local da loja. O sistema deverá funcionar mesmo sem internet, desde que a rede local e o servidor local da loja estejam funcionando.

O foco inicial é atender bem a operação real de uma distribuidora de bebidas, com venda no balcão, retirada, delivery, controle de caixa, estoque, clientes, vasilhame da Coca-Cola, impressão térmica e estrutura fiscal preparada para integração futura.

---

## 2. Decisões principais já fechadas

### 2.1 Produto

- O sistema será inicialmente usado em uma distribuidora familiar.
- A venda será majoritariamente para CPF.
- A operação terá balcão/loja física, delivery, venda por WhatsApp e retirada no local.
- O cliente poderá retirar na loja ou receber por entrega.
- Todas as bebidas serão vendidas como geladas, sem preço diferente para quente/gelada.
- O controle de vasilhame será necessário apenas para produtos retornáveis da Coca-Cola.
- A V1 trabalhará com venda direta, sem comanda e sem orçamento.
- Fiado/crediário ainda não será prioridade, mas a modelagem deve permitir evolução futura.
- Multi-caixa e multi-filial devem ser pensados desde a arquitetura, mas não precisam ser ativados na primeira operação.
- TEF/maquininha integrada ficará para versão futura.

### 2.2 Estratégia da V1

A V1 será um sistema web local-first.

Isso significa:

- O sistema roda em um servidor local na loja.
- O frontend é acessado pelo navegador.
- Computadores e celulares na mesma rede local podem acessar o sistema.
- A operação não depende da internet para vender.
- O backend local centraliza as regras de negócio.
- O banco de dados local fica no servidor da loja.
- A sincronização com servidor central será preparada, mas poderá entrar depois da primeira operação local.

---

## 3. Arquitetura definida para a V1

### 3.1 Stack principal

Proxy-reverso:
- Nginx

Frontend:

- Angular
- Interface web responsiva
- Acesso via browser no PC do caixa, celular, tablet ou notebook na mesma rede

Backend local:

- Python
- FastAPI
- API local responsável pelas regras de negócio
- Comunicação com Keycloak
- Impressão térmica
- FiscalProvider plugável
- Backup local
- Estrutura futura de sincronização

Banco local:

- PostgreSQL local
- Banco da aplicação
- Banco/schema separado para Keycloak, se necessário

Autenticação e autorização:

- Keycloak local
- O frontend não se comunica diretamente com o Keycloak
- Apenas o backend FastAPI se comunica com o Keycloak
- O frontend chama o backend, e o backend gerencia login, sessão, tokens e validação

Servidor central futuro:

- FastAPI central
- PostgreSQL central
- Sincronização, dashboard remoto, SaaS, multiempresa, backup em nuvem e licenciamento

---

## 4. Arquitetura conceitual

```text
┌──────────────────────────────┐
│ PC do caixa                   │
│ Browser com Angular           │
└───────────────┬──────────────┘
                │
┌───────────────┴──────────────┐
│ Celular na mesma rede         │
│ Browser com Angular           │
└───────────────┬──────────────┘
                │ rede local
                ↓
┌──────────────────────────────┐
│ Servidor local da loja        │
│                              │
│ FastAPI                      │
│ - autenticação               │
│ - autorização                │
│ - produtos                   │
│ - vendas                     │
│ - caixa                      │
│ - estoque                    │
│ - delivery                   │
│ - impressão térmica          │
│ - fiscal provider            │
│ - sync future-ready          │
└───────────────┬──────────────┘
                │
                ↓
┌──────────────────────────────┐
│ Keycloak local                │
│ - usuários                   │
│ - cargos                     │
│ - autenticação               │
│ - tokens                     │
└──────────────────────────────┘
                │
                ↓
┌──────────────────────────────┐
│ PostgreSQL local              │
│ - banco da aplicação          │
│ - banco/schema do Keycloak    │
└───────────────┬──────────────┘
                │ internet futura
                ↓
┌──────────────────────────────┐
│ FastAPI central futura    V2 │
└───────────────┬──────────────┘
                ↓
┌──────────────────────────────┐
│ PostgreSQL central futuro V2 │
└──────────────────────────────┘
```

---

## 5. Como o acesso funcionará

O sistema será acessado via navegador:

```text
http://servidor-local
```

Ou, em desenvolvimento:

```text
http://localhost:4200
```

Na loja, o servidor local poderá estar em um computador principal. Os outros dispositivos acessam esse servidor pela rede local.

Exemplos de uso:

- O caixa acessa pelo computador do balcão.
- O dono acessa pelo celular na mesma rede para acompanhar vendas e faturamento.
- Um notebook pode acessar para cadastro de produtos ou conferência de estoque.

Importante:

- Se a internet cair, o sistema continua funcionando na rede local.
- Se a rede local cair, os dispositivos não acessam o servidor.
- Se o servidor local desligar, o sistema para.
- O servidor local deve iniciar automaticamente com a máquina.

---

## 6. Módulos da V1

A V1 deve conter os seguintes módulos:

1. Autenticação e usuários
2. Cargos e permissões
3. Produtos
4. Estoque
5. PDV / vendas
6. Pagamentos manuais
7. Caixa
8. Delivery
9. Clientes
10. Impressão térmica
11. FiscalProvider mockado
12. Configurações da loja
13. Backup local
14. Estrutura inicial de sincronização

---

## 7. O que fica fora da primeira entrega operacional

Os itens abaixo podem ser planejados, mas não devem bloquear a primeira entrega:

- TEF/maquininha integrada
- Pix automático
- Gateway fiscal real
- Emissão fiscal real direta
- SaaS completo
- Multi-filial
- App do entregador
- Comanda
- Orçamento
- Fiado/crediário completo
- BI avançado
- Integração contábil

---

## 8. Autenticação e autorização

### 8.1 Decisão principal

A autenticação será feita com Keycloak local, mas o frontend Angular não falará diretamente com o Keycloak.

A regra será:

```text
Angular → FastAPI → Keycloak
```

O frontend sempre chama o backend. O backend será responsável por:

- autenticar usuário no Keycloak;
- renovar sessão/token quando necessário;
- validar usuário logado;
- verificar cargos;
- aplicar permissões;
- bloquear ações não autorizadas;
- registrar auditoria.

### 8.2 Motivo da decisão

Essa abordagem mantém o frontend mais simples e evita expor detalhes de autenticação diretamente no navegador.

Também centraliza as regras de segurança no backend, permitindo maior controle sobre:

- login;
- permissões;
- auditoria;
- autorização de supervisor;
- criação de usuários;
- criação de cargos;
- associação de permissões.

### 8.3 Fluxo de login proposto

```text
1. Usuário acessa o Angular.
2. Angular envia login e senha para o backend FastAPI.
3. FastAPI envia as credenciais ao Keycloak.
4. Keycloak valida as credenciais.
5. FastAPI recebe os tokens do Keycloak.
6. FastAPI cria uma sessão segura para o frontend.
7. Angular passa a chamar o backend autenticado.
8. Backend valida a sessão/token em cada operação protegida.
```

### 8.4 Observação de segurança

O ideal é evitar armazenar dados sensíveis em localStorage no frontend.

Estratégia recomendada:

- usar cookie HTTP-only e Secure quando possível;
- usar SameSite adequado;
- expirar sessão corretamente;
- validar autorização no backend em todas as rotas protegidas;
- nunca confiar apenas em permissões escondidas no frontend.

O frontend pode esconder botões de acordo com permissões, mas a proteção real deve estar no backend.

---

## 9. Cargos iniciais

A V1 começará com dois cargos:

### 9.1 Admin/Dono

Usuário com permissão total sobre o sistema.

Pode:

- acessar todas as áreas;
- cadastrar produtos;
- ajustar estoque;
- vender;
- cancelar venda;
- abrir e fechar caixa;
- fazer sangria e suprimento;
- ver relatórios;
- cadastrar usuários;
- criar cargos;
- editar permissões;
- configurar loja;
- configurar impressão;
- configurar fiscal;
- executar backup;
- autorizar ações sensíveis de outros usuários.

### 9.2 Caixa

Usuário operacional do caixa.

Pode:

- acessar o PDV;
- consultar produtos;
- realizar venda;
- registrar pagamento manual;
- abrir caixa;
- fechar caixa;
- imprimir comprovante;
- cadastrar cliente simples;
- criar pedido delivery;
- atualizar status básico de delivery;
- consultar estoque, se permitido.

Não pode, por padrão:

- alterar preço de produto;
- excluir produto;
- ajustar estoque manualmente;
- cancelar venda sem autorização;
- dar desconto acima do permitido;
- ver relatórios completos;
- mexer em usuários;
- mexer em cargos;
- alterar configurações fiscais;
- alterar configurações da loja;
- executar backup/restauração.

---

## 10. Cargos personalizados

O Admin/Dono poderá criar cargos personalizados futuramente.

Exemplos:

- Gerente
- Estoquista
- Entregador
- Operador de delivery
- Financeiro

A criação de cargos deve funcionar assim:

```text
1. Admin/Dono cria um cargo no sistema.
2. Backend cria/atualiza a representação necessária no Keycloak.
3. Backend grava no banco do PDV quais permissões pertencem ao cargo.
4. Admin/Dono associa usuários ao cargo.
5. Ao autenticar, o backend identifica o cargo e carrega as permissões.
```

---

## 11. Estratégia de autorização

### 11.1 Keycloak

Keycloak será usado para:

- login;
- senha;
- usuários;
- cargos principais;
- emissão/validação de tokens;
- integração de identidade.

### 11.2 Banco do PDV

O banco da aplicação será usado para autorização fina.

Ele guardará:

- usuários espelhados do Keycloak;
- cargos do sistema;
- permissões disponíveis;
- permissões associadas a cargos;
- auditoria de ações sensíveis.

### 11.3 Regra geral

Keycloak responde:

```text
Quem é o usuário?
Qual cargo ele possui?
```

O backend do PDV responde:

```text
Esse cargo pode executar esta ação específica?
```

---

## 12. Permissões iniciais

As permissões devem ser modeladas por módulo e ação.

Exemplos:

```text
products.view
products.create
products.update
products.delete

sales.view
sales.create
sales.cancel
sales.discount
sales.reprint

cash.view
cash.open
cash.close
cash.withdraw
cash.supply

inventory.view
inventory.adjust
inventory.transfer

delivery.view
delivery.create
delivery.update_status
delivery.cancel

customers.view
customers.create
customers.update

containers.view
containers.adjust

reports.view

settings.view
settings.update

users.view
users.create
users.update
users.disable

roles.view
roles.create
roles.update
roles.delete
roles.manage_permissions

backup.run
backup.restore

fiscal.view
fiscal.configure
```

---

## 13. Matriz inicial de permissões

| Permissão | Admin/Dono | Caixa |
|---|---:|---:|
| Ver produtos | Sim | Sim |
| Criar produtos | Sim | Não |
| Editar produtos | Sim | Não |
| Excluir produtos | Sim | Não |
| Ver estoque | Sim | Sim ou limitado |
| Ajustar estoque | Sim | Não |
| Abrir caixa | Sim | Sim |
| Fechar caixa | Sim | Sim |
| Fazer venda | Sim | Sim |
| Cancelar venda | Sim | Não, apenas com autorização |
| Dar desconto | Sim | Limitado ou com autorização |
| Reimprimir comprovante | Sim | Limitado |
| Ver relatórios | Sim | Não ou limitado |
| Ver faturamento do dia | Sim | Limitado |
| Criar cliente | Sim | Sim |
| Editar cliente | Sim | Limitado |
| Criar delivery | Sim | Sim |
| Alterar status delivery | Sim | Sim |
| Ajustar vasilhame | Sim | Limitado |
| Configurações da loja | Sim | Não |
| Criar usuários | Sim | Não |
| Criar cargos | Sim | Não |
| Backup | Sim | Não |
| Configuração fiscal | Sim | Não |

---

## 14. Autorização por supervisor

Algumas ações devem permitir autorização de um Admin/Dono sem trocar o usuário logado no caixa.

Exemplos:

- cancelar venda;
- dar desconto acima do limite;
- realizar sangria;
- ajustar estoque;
- reimprimir comprovante;
- excluir item sensível;
- abrir caixa fora do fluxo esperado.

Fluxo:

```text
1. Caixa tenta executar ação sensível.
2. Backend identifica que ele não tem permissão.
3. Frontend exibe modal de autorização.
4. Admin/Dono informa credenciais.
5. Backend valida essas credenciais no Keycloak.
6. Backend verifica se o Admin/Dono tem a permissão exigida.
7. Se sim, a ação é executada.
8. A auditoria registra:
   - usuário operador;
   - usuário autorizador;
   - ação;
   - entidade afetada;
   - motivo;
   - data/hora.
```

---

## 15. Auditoria

A auditoria é obrigatória para ações sensíveis.

Ações que devem gerar log:

- login;
- logout;
- abertura de caixa;
- fechamento de caixa;
- sangria;
- suprimento;
- cancelamento de venda;
- desconto;
- alteração de produto;
- alteração de preço;
- ajuste de estoque;
- alteração de permissões;
- criação de usuário;
- bloqueio/desbloqueio de usuário;
- configuração fiscal;
- backup;
- restauração;
- reimpressão de comprovante.

Campos sugeridos:

```text
audit_logs
- id
- user_id
- authorizer_user_id
- action
- entity_type
- entity_id
- reason
- metadata
- ip_address
- user_agent
- created_at
```

---

## 16. Módulo de usuários

Funcionalidades da V1:

- login;
- logout;
- usuário logado;
- troca de senha, se viável;
- criação de usuário pelo Admin/Dono;
- ativar/desativar usuário;
- associar usuário a cargo;
- listar usuários;
- editar dados básicos do usuário;
- criar cargo;
- editar cargo;
- associar permissões ao cargo;
- listar permissões disponíveis;
- impedir exclusão de cargo crítico do sistema.

Usuários de sistema iniciais:

- Admin/Dono
- Caixa

Cargos de sistema iniciais:

- ADMIN_DONO
- CAIXA

---

## 17. Estrutura sugerida do backend FastAPI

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
        router.py
        service.py
        schemas.py

      users/
        router.py
        service.py
        repository.py
        schemas.py
        models.py

      roles/
        router.py
        service.py
        repository.py
        schemas.py
        models.py

      products/
        router.py
        service.py
        repository.py
        schemas.py
        models.py

      sales/
        router.py
        service.py
        repository.py
        schemas.py
        models.py

      payments/
        router.py
        service.py
        repository.py
        schemas.py
        models.py

      cash_register/
        router.py
        service.py
        repository.py
        schemas.py
        models.py

      inventory/
        router.py
        service.py
        repository.py
        schemas.py
        models.py

      delivery/
        router.py
        service.py
        repository.py
        schemas.py
        models.py

      containers/
        router.py
        service.py
        repository.py
        schemas.py
        models.py

      printing/
        router.py
        service.py
        providers/
          thermal.py
          mock.py

      fiscal/
        router.py
        service.py
        provider.py
        providers/
          mock.py
          gateway.py
          acbr.py

      settings/
        router.py
        service.py
        repository.py
        schemas.py
        models.py

      backup/
        router.py
        service.py

      sync/
        router.py
        service.py
        repository.py
        schemas.py
        models.py

    migrations/
    tests/
```

---

## 18. Estrutura sugerida do frontend Angular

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

O frontend deve:

- ser responsivo;
- funcionar bem em desktop e celular;
- esconder menus conforme permissões;
- nunca confiar apenas na autorização visual;
- usar interceptor para enviar sessão/token ao backend;
- tratar erro 401 e 403 corretamente;
- suportar telas rápidas para operação de caixa.

---

## 19. Módulo fiscal

A V1 terá FiscalProvider mockado.

Objetivo:

- permitir que o sistema já tenha estrutura fiscal;
- não travar o desenvolvimento por causa da emissão real;
- permitir integração futura com gateway fiscal ou ACBr.

Estrutura conceitual:

```text
FiscalProvider
  - emitir_nfce(venda)
  - cancelar_nfce(documento, motivo)
  - consultar_status(documento)
  - inutilizar_numeracao(...)
```

Implementações futuras:

```text
MockFiscalProvider
GatewayFiscalProvider
ACBrFiscalProvider
SefazDiretoProvider
```

O sistema deve ter tabela para documentos fiscais desde o começo.

Campos sugeridos:

```text
fiscal_documents
- id
- sale_id
- model
- series
- number
- access_key
- status
- xml
- protocol
- environment
- emission_type
- rejection_code
- rejection_message
- created_at
- authorized_at
- cancelled_at
```

---

## 20. Particularidades fiscais de bebidas

O sistema deve permitir cadastro de dados fiscais por produto, mas não deve tentar adivinhar tributação.

Campos importantes:

- NCM
- CEST
- CFOP padrão
- origem da mercadoria
- CST ou CSOSN
- alíquota ICMS
- ICMS-ST
- PIS
- COFINS
- unidade fiscal
- código de barras

Como a operação é no Distrito Federal e envolve bebidas, será necessário validar com contador:

- regime tributário da empresa;
- CFOP correto;
- CST/CSOSN;
- NCM e CEST por produto;
- regras de ICMS-ST;
- venda para CPF;
- venda para CNPJ quando acontecer;
- emissão NFC-e ou NF-e conforme caso.

Na V1, o sistema deve permitir cadastrar esses campos, mas a responsabilidade pelos valores corretos deve ser do contador/empresa.

---

## 21. Impressão térmica

A impressão será responsabilidade do backend local.

Fluxo:

```text
1. Frontend finaliza venda.
2. Backend grava venda.
3. Backend cria item na fila de impressão.
4. Serviço de impressão local imprime comprovante.
```

Tipos de impressão previstos:

- comprovante de venda;
- pedido de delivery;
- fechamento de caixa;
- comprovante de sangria/suprimento;
- DANFE NFC-e no futuro.

O navegador não deve depender de acesso direto à impressora.

---

## 22. Delivery

A V1 terá delivery simples.

Funcionalidades:

- criar venda para retirada ou entrega;
- cadastrar nome, telefone e endereço do cliente;
- taxa de entrega;
- observação;
- status do pedido;
- motorista/entregador em campo livre inicialmente;
- pagamento manual.

Status sugeridos:

```text
CREATED
PAID
SEPARATING
OUT_FOR_DELIVERY
DELIVERED
CANCELLED
```

---

## 23. Vasilhame Coca-Cola

O controle de vasilhame será específico para Coca-Cola retornável.

O sistema deve permitir:

- registrar saída de casco;
- registrar entrada de casco;
- associar movimentação a venda;
- associar movimentação a cliente quando houver;
- consultar saldo de casco;
- ajustar saldo com permissão.

Modelo conceitual:

```text
container_movements
- id
- customer_id
- sale_id
- container_type
- movement_type
- quantity
- notes
- created_at
```

Tipos de movimento:

```text
ENTRADA
SAIDA
AJUSTE
```

---

## 24. Caixa

O módulo de caixa deve controlar:

- abertura de caixa;
- fechamento de caixa;
- saldo inicial;
- vendas por forma de pagamento;
- sangria;
- suprimento;
- diferença de caixa;
- operador responsável;
- auditoria.

Formas de pagamento da V1:

- dinheiro;
- Pix manual;
- cartão manual;
- múltiplas formas na mesma venda, se possível.

TEF e Pix automático ficam para versão futura.

---

## 25. Produtos e estoque

Produtos devem conter:

- nome;
- código de barras;
- categoria;
- preço;
- unidade;
- estoque atual;
- estoque mínimo;
- ativo/inativo;
- campos fiscais;
- indicação de vasilhame quando aplicável.

Estoque deve suportar:

- entrada manual;
- baixa automática por venda;
- ajuste manual com motivo;
- histórico de movimentações;
- relatório de produtos mais vendidos;
- alerta de estoque baixo.

---

## 26. Sincronização futura

Mesmo que a sincronização com servidor central entre depois, a V1 deve ser preparada.

Recomendações:

- usar UUID como ID primário;
- incluir company_id e branch_id nas tabelas principais;
- incluir created_at, updated_at e deleted_at;
- incluir sync_status quando fizer sentido;
- registrar eventos locais em uma tabela sync_queue.

Exemplo:

```text
sync_queue
- id
- entity_type
- entity_id
- action
- payload
- status
- attempts
- last_error
- created_at
- processed_at
```

Status:

```text
PENDING
PROCESSING
DONE
FAILED
RETRY
```

---

## 27. Backup local

Como a V1 usará PostgreSQL local, backup é obrigatório.

O sistema deve prever:

- backup manual pelo Admin/Dono;
- backup automático diário;
- armazenamento em pasta local configurável;
- logs de backup;
- alerta de falha de backup;
- backup do banco da aplicação;
- backup do banco/schema do Keycloak.

No futuro:

- backup criptografado em nuvem;
- envio ao servidor central;
- política de retenção configurável.

---

## 28. Infraestrutura local sugerida

Serviços locais:

- PostgreSQL
- Keycloak
- FastAPI
- Angular build servido localmente

Opções de execução:

1. Docker Compose local
2. Instalação direta no computador da loja
3. Instalador futuro para clientes comerciais

Para desenvolvimento, Docker Compose é recomendado.

Para a V1 familiar, pode ser feito setup manual ou por script.

Para comercializar, será necessário criar processo de instalação mais simples.

---

## 29. Como servir o Angular

Opção recomendada para V1:

```text
FastAPI serve o build do Angular
```

Assim o usuário acessa apenas:

```text
http://servidor-local
```

Isso aqui vai entrar na V1:

```text
Nginx serve Angular
FastAPI serve /api
Keycloak serve /auth
```

Essa alternativa é mais profissional, mas adiciona complexidade na instalação.

---

## 30. Prioridade de desenvolvimento sugerida

Ordem recomendada:

1. Estrutura do repositório
2. Docker Compose local com PostgreSQL e Keycloak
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

---

## 31. Objetivo da V1

A V1 deve permitir que a distribuidora familiar opere no dia a dia com:

- cadastro de produtos;
- venda rápida no balcão;
- controle de caixa;
- pagamentos manuais;
- retirada e entrega;
- controle de estoque;
- clientes;
- vasilhame Coca-Cola;
- impressão térmica;
- usuários com permissões;
- segurança via Keycloak local;
- auditoria;
- backup local;
- preparação para fiscal real;
- preparação para sincronização futura.

A prioridade é criar uma base sólida, modular e comercializável, sem tentar resolver todos os problemas da V2 na primeira entrega.

---

## 32. Princípios técnicos do projeto

- Backend é a fonte da verdade.
- Frontend nunca acessa Keycloak diretamente.
- Frontend nunca decide autorização sozinho.
- Toda ação sensível é validada no backend.
- Toda ação sensível gera auditoria.
- Sistema deve funcionar sem internet.
- Sistema depende da rede local e do servidor local.
- Banco local é PostgreSQL.
- O código deve ser modular desde o início.
- Fiscal deve ser plugável.
- Impressão deve ser desacoplada da venda.
- Sincronização futura deve ser considerada no modelo de dados.
- IDs devem preferencialmente ser UUID.
- Multiempresa e filial devem ser previstos com company_id e branch_id.

---

## 33. Resumo final da arquitetura V1

```text
Angular responsivo
        ↓
FastAPI local
        ↓              ↘           NGIX local
PostgreSQL local        Keycloak local
        ↓
Backup local
        ↓
Sincronização futura
        ↓
FastAPI central futura
        ↓
PostgreSQL central futuro
```

Esta é a base acordada para o projeto PDV da distribuidora de bebidas.

