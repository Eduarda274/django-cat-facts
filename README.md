# Cat Facts ^.^

Olá :)

Esse é um mini projeto em Django que consome uma API pública de curiosidades sobre gatos
e salva os dados no banco de dados para visualização no Django Admin.

## Funcionalidades

- Consumo de API externa (`catfact.ninja`)
- Tratamento de bloqueio HTTP (User-Agent)
- Persistência de dados com Django ORM
- Interface administrativa com Django Admin
- Página inicial simples com ações

## Tecnologias

- Python 3
- Django
- SQLite
- HTML básico

## Como rodar o projeto

```bash
python -m venv venv
venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver



## Como acessar :


Home: http://127.0.0.1:8000/

Admin: http://127.0.0.1:8000/admin/