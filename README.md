## TODO

Categoria,Tarefa,Detalhes da Implementação,Status
- [ ] I. Base Compartilhada (core),,,
- [ ] 1. Modelos de Usuário,Implementar core.Perfil,Estender o modelo User do Django e criar uma chave estrangeira para core.Customer (Tenant).
- [ ] 2. Context Processor,Criar e Registrar o modulos_ativos_context,"Expor request.tenant (e seus campos lms_ativo, erp_ativo, etc.) a todos os templates."
- [ ] 3. Decorator de Segurança,Finalizar modulo_necessario(key),"Usar getattr(request.tenant, key.lower()) para proteger as views de Tenant."
- [ ] 4. Página de Erro,Criar URL e View de Fallback,Implementar a view e o template para core:modulo_desativado (acesso negado).
- [ ] II. Estruturação dos Módulos (TENANT_APPS),,,
- [ ] 5. lms (Cursos),Criar Modelos Principais,"Curso, Modulo, Aula, Inscricao, Certificado."
- [ ] 6. erp (Gestão),Criar Modelos Principais,"Turma, Matricula, Professor, Frequencia, Nota."
- [ ] 7. media_content (Marketing/Conteúdo),Criar Modelos Principais,"Post (Blog/Notícia), Evento (Lives/Workshops), MaterialApoio (Downloads)."
- [ ] 8. Outros Módulos,Criar Modelos e Lógica,"financial (Transações/Assinaturas), support (Tickets/FAQ)."
- [ ] III. Implementação da Modularidade,,,
- [ ] 9. Roteamento Condicional,Mapear URLs dos Apps,"No ROOT_URLCONF (urls.py), incluir as URLs dos Apps de Tenant (ex: path('cursos/', include('lms.urls'))) de forma condicional, baseada no settings ou na verificação de Tenant."
- [ ] 10. Aplicação do Decorator,Proteger Views de Tenant,"Aplicar o @modulo_necessario em todas as views principais (lms.views, erp.views, etc.)."
- [ ] 11. Frontend Dinâmico,Menu de Navegação,Usar a variável MODULOS_ATIVOS no template base para exibir/esconder os links de navegação dos módulos.
- [ ] IV. Testes e Setup de Produção,,,
- [ ] 12. Teste de Acesso (Backend),Validação de Segurança,Criar um Tenant de teste com o LMS desativado e verificar se o acesso a /cursos/ é bloqueado pelo decorator.
- [ ] 13. Teste de Configuração,Criação de Novo Tenant,"Criar um novo Customer via shell (ou Admin), associar um novo Domain e garantir que o novo schema seja criado e migrado com sucesso."
- [ ] 14. Setup do Admin,Registrar Modelos,"Registrar todos os novos modelos (Curso, Turma, Post, etc.) no Django Admin."
- [ ] 15. Finalização de Migrações,Rodar Migrações Finais,Rodar makemigrations e migrate_schemas após a implementação de todos os modelos.

```
Com a arquitetura de *multi-tenancy* usando `django-tenants`, o processo de migração não é o comando simples `migrate` do Django. Ele é dividido e precisa ser direcionado.

A sua nova tabela (`core.Perfil`) pertence ao seu App `core`, que é listado no **`SHARED_APPS`** (o schema público).

Aqui está o processo exato para rodar a migração da sua tabela `core.Perfil`:

## 🛠️ Processo de Migração da Tabela `core.Perfil`

Você precisa executar os comandos na ordem correta:

### Passo 1: Criar o Arquivo de Migração para o App `core`

Você deve usar o comando `makemigrations` e especificar o App `core` para criar o arquivo que contém as instruções para construir a tabela `core_perfil`.

```bash
uv run manage.py makemigrations core
```

  * **Resultado esperado:** Um novo arquivo será criado em `core/migrations/` (ex: `0002_perfil_role.py`).

### Passo 2: Aplicar a Migração ao Schema Compartilhado (`public`)

Como a tabela `core.Perfil` (e `core.Customer`) faz parte da infraestrutura global, ela deve ser criada apenas no *schema* principal (`public`).

Use o comando `migrate_schemas` com o parâmetro `--shared`:

```bash
uv run manage.py migrate_schemas --shared
```

  * **Resultado esperado:** Este comando aplicará a nova migração (`0002_perfil_role.py`) no schema `public` do seu PostgreSQL, criando a tabela `core_perfil`.

### 🚨 Importante: Migração dos `TENANT_APPS`

Lembre-se que, a partir de agora, se você fizer qualquer mudança em um modelo de um App de Tenant (ex: `lms`, `erp`), você precisará fazer o seguinte:

1.  **Criar o arquivo:** `uv run manage.py makemigrations nome_do_app`
2.  **Aplicar a todos os clientes:** `uv run manage.py migrate_schemas` (sem `--shared`)

Isso garante que a mudança seja propagada para todos os schemas de clientes que você já tem no sistema.

**Portanto, para o `core.Perfil`, o comando final é o do Passo 2:** `uv run manage.py migrate_schemas --shared`.
```