SICOP - Sistema de Controle de Pacientes
========================================

Descrição
---------
O SICOP é uma aplicação web desenvolvida em Django para cadastrar pacientes,
registrar atendimentos e acompanhar o status dos procedimentos realizados.

O cadastro da tela "Novo Paciente" é salvo em duas tabelas relacionadas:

- pacientes_paciente: dados pessoais do paciente.
- pacientes_atendimento: dados do procedimento ou atendimento.

Um paciente pode possuir vários atendimentos.

Tecnologias
-----------
- Python
- Django
- SQLite para desenvolvimento local
- HTML e CSS

Como executar localmente
------------------------
1. Instale as dependências:

   pip install -r requirements.txt

2. Execute as migrações:

   python manage.py migrate

3. Inicie o servidor:

   python manage.py runserver

4. Acesse no navegador:

   http://127.0.0.1:8000/

Banco de dados
--------------
No desenvolvimento local, o banco utilizado é o arquivo db.sqlite3,
localizado na raiz do projeto.

Esse arquivo está listado no .gitignore e não deve ser enviado ao GitHub,
pois pode conter dados cadastrados durante os testes.

Configuração para teste online
------------------------------
Para publicar uma versão de demonstração, configure as variáveis de ambiente:

- DJANGO_SECRET_KEY: chave secreta da aplicação.
- DJANGO_DEBUG=False: desativa o modo de depuração.
- DJANGO_ALLOWED_HOSTS: domínios autorizados, separados por vírgula.

Use somente dados fictícios no ambiente de demonstração. Não publique nomes,
CPF, CNS, contatos ou informações reais de pacientes.

Observação
----------
O GitHub armazena o código do projeto, mas não executa a aplicação Django.
Para disponibilizar o sistema online, é necessário utilizar uma hospedagem
compatível com Django, como Render, Railway ou outra plataforma semelhante.
