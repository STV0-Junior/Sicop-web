# SICOP: próximos passos da migração VBA para Django

## Objetivo

Transformar o SICOP desenvolvido em Excel/VBA em uma aplicação web usando Django,
HTML, CSS e banco de dados, mantendo as funções apresentadas na documentação do
sistema original.

Fonte do levantamento inicial: `Apresentacao_SICOP_Introducao.pptx.pdf`.

## Estado atual

### Confirmado no código

- Projeto Django estruturado e publicado no GitHub.
- Banco SQLite configurado para desenvolvimento local.
- Models `Paciente` e `Atendimento` criados.
- Relação de um paciente para vários atendimentos.
- Cadastro combinado de paciente e primeiro atendimento.
- Busca por nome e pelo campo único `cpf_cns`.
- Acompanhamento com filtro de status na view.
- Status `pendente`, `confirmado`, `sem_retorno` e `desistencia`.
- Registro de observação e datas do primeiro e segundo aviso.
- Cálculo de dias restantes do boleto.
- Classificação de alerta: verde, amarelo, vermelho e vencido.
- Link básico para abrir o WhatsApp usando o contato do paciente.
- Migrações iniciais do banco presentes.
- `python manage.py check` executado com sucesso no ambiente virtual.
- README com instruções de instalação e execução.

### Parcial ou bloqueado por ausência de arquivos

- A view de detalhe referencia `detalhe_paciente.html`, mas esse template não está presente.
- As views de edição referenciam `editar_paciente.html` e `editar_atendimento.html`, também ausentes.
- As views de exclusão referenciam `confirmar_exclusao.html`, ausente.
- Por isso, busca e acompanhamento podem abrir, mas abrir, editar ou excluir registros pode falhar com erro de template.
- O VBA separa `CPF` e `CNS`; o Django atual usa `cpf_cns` em um único campo.
- A tela de acompanhamento ainda não reproduz todas as abas e visões do VBA.
- Os limiares dos alertas foram definidos no Django, mas ainda não foram comparados com a regra real do VBA.
- O cadastro precisa ser comparado campo a campo com a documentação do VBA.
- O link do WhatsApp abre a conversa, mas ainda não monta uma mensagem padronizada nem registra o envio.
- Não há testes automatizados relevantes para os fluxos principais.
- O formulário `BuscaForm` e o import `Count` não participam do fluxo atual.
- O admin chama propriedades como `obj.nivel_alerta()` e `obj.label_alerta()` com parênteses, embora sejam `@property`.

### Ainda não implementado

- Templates de detalhe, edição e confirmação de exclusão.
- Tela específica de lembretes.
- Telas ou filtros equivalentes para confirmados, sem retorno e desistências.
- Mensagem padronizada e registro de comunicação no WhatsApp.
- Banco de dados ou relatório no formato e-SUS.
- Exportação para CSV ou Excel.
- Relatórios e impressão.
- Login e controle de usuários.
- Permissões de acesso.
- Banco PostgreSQL para uma publicação online.
- Configuração completa de produção.

## Funções identificadas no PDF

### Tela inicial

- Abrir novo paciente.
- Buscar paciente.
- Abrir acompanhamento.

### Novo paciente

Dados do paciente:

- CPF.
- CNS.
- Nome do paciente.
- Data de nascimento.
- Contato.
- Opção de contato não informado.

Dados do atendimento:

- Tipo de procedimento.
- Procedimento.
- ACS.
- Contato do ACS.
- Horário.
- Data.
- Local.
- Salvar.
- Enviar comunicação.

### Busca de paciente

- Buscar por CPF ou CNS.
- Consultar nome.
- Consultar data de nascimento.
- Consultar contato.
- Consultar dados do atendimento.

### Acompanhamento

- Buscar CPF ou CNS.
- Exibir paciente e procedimento.
- Exibir data do boleto.
- Registrar data de aviso.
- Atualizar status.
- Registrar observação.
- Enviar comunicação.
- Salvar alteração.

### Armazenamento e relatórios

- Banco de pacientes.
- Lembretes.
- Confirmados.
- Sem retorno.
- Desistências.
- Banco de dados e-SUS.

## Ordem recomendada de implementação

### Fase 1: fazer o CRUD funcionar de ponta a ponta

1. Criar `detalhe_paciente.html`.
2. Criar `editar_paciente.html`.
3. Criar `editar_atendimento.html`.
4. Criar `confirmar_exclusao.html`.
5. Corrigir o painel administrativo para acessar propriedades sem `()`.
6. Executar `python manage.py migrate` e confirmar as migrações.
7. Testar manualmente cadastro, busca, detalhe, edição e exclusão.
8. Criar testes automatizados para esses fluxos.

### Fase 2: ajustar o banco ao VBA

1. Separar `cpf` e `cns` no modelo `Paciente`.
2. Criar e executar a migration correspondente.
3. Atualizar formulários, views, buscas e templates.
4. Definir quais campos devem ser obrigatórios.
5. Confirmar os campos de e-SUS: CPF, CNS, nome, sexo, nascimento e contato.

### Fase 3: reproduzir o fluxo principal

1. Revisar a tela inicial.
2. Ajustar a tela de novo paciente.
3. Ajustar a busca e os detalhes do paciente.
4. Revisar o acompanhamento.
5. Criar filtros para pendentes, confirmados, sem retorno e desistências.
6. Criar a tela de lembretes.

### Fase 4: comunicação

1. Montar mensagens padronizadas.
2. Ajustar o link atual para abrir o WhatsApp com mensagem preenchida.
3. Usar o contato do paciente ou do ACS conforme o fluxo definido.
4. Registrar no atendimento a data do aviso enviado.

### Fase 5: e-SUS e relatórios

1. Criar consulta com os campos exigidos pelo e-SUS.
2. Criar exportação CSV.
3. Avaliar exportação XLSX.
4. Criar relatório para impressão.
5. Validar os dados exportados com o formato usado no VBA.

### Fase 6: segurança e publicação

1. Criar autenticação.
2. Criar usuário de teste.
3. Configurar `DEBUG=False` em produção.
4. Usar `SECRET_KEY` por variável de ambiente.
5. Configurar `ALLOWED_HOSTS`.
6. Configurar arquivos estáticos.
7. Avaliar PostgreSQL para hospedagem online.
8. Publicar em uma plataforma compatível com Django.
9. Testar cadastro, busca, acompanhamento e exportação online.

## Critério para considerar uma função migrada

Uma função será considerada concluída quando:

- Existir uma tela web equivalente.
- Os dados forem salvos corretamente no banco.
- As validações forem equivalentes ao VBA.
- O resultado visual e funcional for conferido.
- Houver pelo menos um teste manual documentado.
- A função não quebrar os fluxos já existentes.

## Próxima tarefa recomendada

A próxima tarefa técnica é completar os quatro templates ausentes. Essa é a
prioridade porque as rotas de detalhe, edição e exclusão já existem, mas não
conseguem concluir o fluxo sem suas telas HTML.

Depois de estabilizar o CRUD, devemos separar `CPF` e `CNS`, criar os filtros
equivalentes às abas do VBA e implementar a exportação e-SUS.

## Resumo do ponto atual

O projeto tem uma base funcional de cadastro, busca e acompanhamento, mas ainda
não é uma cópia web completa do SICOP VBA. O principal bloqueio imediato não é
a hospedagem: são os templates ausentes e a falta de testes comparativos.
