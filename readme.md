# API - Biblioteca
    O projeto de estudos, que consiste em um sistema simples de gerenciamento de títulos de livros, 
    permitindo o ciclo completo de manipulação de dados (CRUD) através de alguns endpoints HTTP.

## Estrutura
    📁 PROJ_BIBLIOTECA_API
    ├── 📁 app
    │    ├──__init__.py
    │    ├── asgi.py
    │    ├── settings.py
    │    ├── urls.py          
    │    └── wsgi.py
    ├── 📁 biblio
    │    ├──📁 migrations        
    │    ├──__init__.py
    │    ├──admin.py
    │    ├──apps.py
    │    ├──models.py
    │    ├──tests.py
    │    └──view.py
    ├── .gitignore
    ├── db.sqlite3
    ├── manage.py
    ├── readme.md
    └── requirements.txt

## Funcionalidade
    A aplicação foi construída para prática de estudos de API utilizando framework Django (Model-View-Template). 
    Contudo sem as vantagens do DRF (Django Rest Framework). 
    Pois o objetivo era compreender, de forma mais manual, em formato JSON, os principais aspectos, particulridades da construção de uma API.
    * Modelo de dados (models.py): Aqui chamei a entidade (classe) de "Titles", com os campos para nome, autor, gênero e ano de publicação;
    * Endpoints da API (urls.py): 
        - titles/: Aqui estabeleci a rota para listagem geral e criação de novos livros.
        - titles/<int:pk>/: Aqui defini a rota dinâmica para manipulação (onde ocorre a consulta, atualização e exclusão de um livro), conforme ID.

    * Lógica de Negócio (views.py):
        - Método GET: Recupera a lista de livros ou detalhes de um livro específico;
        - Método POST: Recebe dados em JSON para persistir um novo livro no banco de dados;
        - Método PUT: Realiza atualização completa dos dados de um livro existente;
        - Método DELETE: Deleta/exclui livro, conforme ID.

## Particularidades no desenvolvimento
    * Conforme dito este exercício teve como ênfase a manipulação manual de JSON, pois difere do uso de bibliotecas como o Django REST Framework. 
    Ou seja, este projeto utilizou o JsonResponse nativo do próprio Django, além da biblioteca json para decodificar o corpo das requisições (request.body). 

    * Devido algumas restrições segurança do Django, bem como do acesso ao banco de dados, foi necessário o uso do decorador de Segurança - CSRF: @csrf_exempt. 
    Seu uso permitiu que as rotas recebessem requisições POST, PUT e DELETE externos (Neste projeto foi utilizado o Postman) sem a necessidade de tokens de formulário HTML tradicionais.

    * Para situações de erros foi utilizado a função "get_object_or_404". 
    Este tratamento garante que a API responda corretamente com um erro 404 caso o usuário tente acessar um livro que não existe no banco de dados.

## Pré-requisitos
    Python 3.14.0
    Django 6.0.2
    JSON para comunicação

## Clonar pasta do projeto
   * Clonar: https://github.com/MagnumRR/API-BIBLIO.git
   
## Utilização/comandos
    Importante a criação de um ambiente virtual. O desenvolvimento deste projeto foi realizado no sistema operacional Windows.        
    * Criação do ambiente virtual:
        python -m venv venv
    * Ativando:    
        .\venv\Scripts\activate

    * Instalação do Django:
        pip install django

    Criando o coração do projeto:
        django-admin startproject app

    Criando pasta do projeto ("biblio"):
        python manage.py startapp biblio         

    * Varificação e migração de tabelas:
        Comando: 
        1) python manage.py makemigrations
        2) python manage.py migrate

    * Iniciando o servidor local:
        python manage.py runserver

    * Criação de superusuário para acesso ao Admin do Django:
        python manage.py createsuperuser
        - Informar um nome.
        - Informar um email.
        - Informar uma senha.
        
    * Obs: não esquercer de adicionar o projeto nas configurações do Django (settings.py > INSTALLED_APPS = [])

    * Os testes e consumo da API foi realizado utilizando o Postman    

## Autor
   Magnum Ribeiro Rodrigues dos Santos                      