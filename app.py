import os
from decimal import Decimal, InvalidOperation
from flask import Flask, request, jsonify, render_template, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'postgresql+psycopg2://postgres:0000@localhost:5432/coffee_shop')
app.secret_key = os.getenv('SECRET_KEY') or os.urandom(32)
db = SQLAlchemy(app)

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='user')

class Coffee(db.Model):
    __tablename__ = 'coffee'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Numeric(10, 2), nullable=False)

@app.route('/registration')
def registration():
    return render_template('registration.html')

@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')
    if not username or not password or len(username) > 50:
        return jsonify({'error': 'Проверьте все поля'}), 400
    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'Такой логин уже существует'}), 409
    db.session.add(User(username=username, password=generate_password_hash(password), role='user'))
    db.session.commit()
    return jsonify({'message': 'Регистрация успешна'}), 201

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/authorize', methods=['POST'])
def authorize():
    session.clear()
    user = User.query.filter_by(username=request.form.get('username')).first()
    if user and check_password_hash(user.password, request.form.get('password', '')):
        session['user_id'] = user.id
        session['role'] = user.role
        return jsonify({'message': 'Авторизация успешна', 'role': user.role})
    return jsonify({'error': 'Неверный логин или пароль'}), 401

@app.route('/')
def catalog():
    return render_template('index.html', coffees=Coffee.query.all(), role=session.get('role'))

def save_coffee(coffee):
    name = request.form.get('name', '').strip()
    try:
        price = Decimal(request.form.get('price', ''))
        if not price.is_finite() or price < Decimal('0.01') or price > Decimal('99999999.99'):
            raise ValueError()
    except (InvalidOperation, ValueError):
        return jsonify({'error': 'Некорректная цена'}), 400
    if not name or len(name) > 100:
        return jsonify({'error': 'Проверьте название'}), 400
    coffee.name = name
    coffee.description = request.form.get('description', '')
    coffee.price = price
    db.session.add(coffee)
    db.session.commit()
    return jsonify({'message': 'Кофе сохранён'})

@app.route('/coffee', methods=['POST'])
def add_coffee():
    if session.get('role') != 'admin':
        return jsonify({'error': 'Недостаточно прав'}), 403
    return save_coffee(Coffee())

@app.route('/coffee/<int:id>', methods=['PUT'])
def edit_coffee(id):
    if session.get('role') != 'admin':
        return jsonify({'error': 'Недостаточно прав'}), 403
    coffee = db.session.get(Coffee, id)
    if not coffee:
        return jsonify({'error': 'Кофе не найден'}), 404
    return save_coffee(coffee)

@app.route('/coffee/<int:id>', methods=['DELETE'])
def delete_coffee(id):
    if session.get('role') != 'admin':
        return jsonify({'error': 'Недостаточно прав'}), 403
    coffee = db.session.get(Coffee, id)
    if not coffee:
        return jsonify({'error': 'Кофе не найден'}), 404
    db.session.delete(coffee)
    db.session.commit()
    return jsonify({'message': 'Кофе удалён'})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, use_reloader=False)
