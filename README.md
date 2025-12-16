# Blog Microservices (Flask + PostgreSQL)

## Описание
Проект состоит из двух микросервисов:
- **User Service (порт 5001)** — управление пользователями.
- **Post Service (порт 5002)** — публикации пользователей.

Оба сервиса подключаются к одной базе данных PostgreSQL `blog_db`.

---

## Структура БД
**users**
- id (PK)
- username (unique)
- email

**posts**
- id (PK)
- title
- content
- user_id (FK → users.id)

---

##  Запуск проекта

1. Создание базы данных:
   ```sql
   CREATE DATABASE blog_db;
   
2. Установка зависимостей:
   ```bash
   pip install -r requirements.txt

3. Запуск в разных терминалах
   ```bash
   python user_service.py
   python post_service.py

