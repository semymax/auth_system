English | [Português](README.pt-BR.md)

# Basic authentication system

A basic system build with Python, SQLite3 and click for a CLI (Command Line Interface). This project was build for learning purposes, focusing on backend fundamentals and security best practices.

## Features

- User registration
- Secure password hashing (using bcrypt)
- User authentication
- SQLite database
- Clean layered architecture

## Usage

```bash
pip install -r requirements.txt

python cli.py register amanda
python cli.py login amanda
```

## Project structure

```md
├── auth
│  ├── database.py
│  ├── repository.py
│  ├── security.py
│  └── service.py
└── cli.py
```
