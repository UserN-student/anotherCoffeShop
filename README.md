# CoffeeShop
Создайте базу coffee_shop в PostgreSQL. Таблицы создаются при запуске.

CMD:
```
py -m pip install -r requirements.txt
set DATABASE_URL=postgresql+psycopg2://postgres:ВАШ_ПАРОЛЬ@localhost:5432/coffee_shop
py app.py
```
Откройте http://127.0.0.1:5000/registration и зарегистрируйтесь.
Для назначения администратора выполните в PostgreSQL:
```sql
UPDATE users SET role = 'admin' WHERE username = 'ВАШ_ЛОГИН';
```
Войдите через /login. Администратор может добавлять, редактировать и удалять кофе.
Пароль 0000 в app.py — пример из презентации, не используйте его для реального сервера. Проект предназначен для локального учебного запуска.
