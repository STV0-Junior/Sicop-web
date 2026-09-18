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

Como executar no computador do professor
----------------------------------------
O projeto pode ser executado localmente no computador do professor. Nesse
caso, o sistema abre no navegador dele e o banco fica salvo nesse computador.

1. Instale o Python 3.12 ou superior:

   https://www.python.org/downloads/

   No Windows, marque a opcao "Add Python to PATH" durante a instalacao.

2. Instale o Git:

   https://git-scm.com/downloads

3. Abra o terminal ou PowerShell e clone o projeto:

   git clone https://github.com/STV0-Junior/Sicop-web.git
   cd Sicop-web

4. Crie um ambiente virtual:

   Windows PowerShell:
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

   Linux:
   python3 -m venv .venv
   source .venv/bin/activate

5. Instale as dependencias:

   Windows:
   python -m pip install -r requirements.txt

   Linux:
   python3 -m pip install -r requirements.txt

6. Crie as tabelas do banco:

   Windows:
   python manage.py migrate

   Linux:
   python3 manage.py migrate

7. Inicie o servidor:

   Windows:
   python manage.py runserver

   Linux:
   python3 manage.py runserver

8. Abra no navegador:

   http://127.0.0.1:8000/

Para encerrar o servidor, volte ao terminal e pressione Ctrl+C.

Se o PowerShell bloquear a ativacao do ambiente virtual, execute o PowerShell
como usuario normal e rode uma vez:

   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

Depois, tente novamente o comando de ativacao.

Como atualizar o projeto
------------------------
Se o projeto já estiver instalado no computador, abra o terminal dentro da
pasta Sicop-web e ative o ambiente virtual antes de atualizar.

1. Baixe as atualizações do GitHub:

   git pull

2. Se o arquivo requirements.txt tiver sido alterado, atualize as dependencias:

   python -m pip install -r requirements.txt

   No Linux, também pode ser usado:

   python3 -m pip install -r requirements.txt

3. Aplique novas alterações no banco de dados:

   python manage.py migrate

4. Inicie o sistema:

   python manage.py runserver

Depois, acesse http://127.0.0.1:8000/ no navegador.

Para enviar alterações para o GitHub, use:

   git status
   git add .
   git commit -m "Descreva a alteração realizada"
   git push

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

GitHub Pages
------------
O GitHub Pages nao executa este projeto porque ele e uma aplicacao Django,
que precisa de Python, banco de dados e um servidor web. O Pages serve apenas
arquivos estaticos, como HTML, CSS e JavaScript.

Para o professor acessar por um link sem instalar nada, publique o projeto em
uma hospedagem que execute Django, como Render, Railway ou outra semelhante.
Nesse caso, sera necessario configurar as variaveis de ambiente e um banco de
dados para a aplicacao.

Observação
----------
O GitHub armazena o código do projeto, mas não executa a aplicação Django.
Para disponibilizar o sistema online, é necessário utilizar uma hospedagem
compatível com Django, como Render, Railway ou outra plataforma semelhante.
