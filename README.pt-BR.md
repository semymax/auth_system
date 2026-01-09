[English](README.md) | Português

# Sistema de autenticação básico

Um sistema básico construído com Python, SQLite3 e click para a CLI (Command Line Interface - Interface de Linha de Comando). Este projeto foi desenvolvido a próposito de aprendizado, com foco em bases fundamentais de backend e nas melhores práticas de segurança.

## Recursos

- Registro de usuário
- Uso seguro de hashes de senha (usando bcrypt)
- Autenticação de usuário
- Base de dados SQLite
- Arquitetura limpa e em camadas

## Uso

```bash
pip install -r requirements.txt

python cli.py register amanda
python cli.py login amanda
```

## Estrutura do projeto

```md
├── auth
│  ├── database.py
│  ├── repository.py
│  ├── security.py
│  └── service.py
└── cli.py
```
