from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash
from flask import Flask, request, jsonify, render_template, session

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = (
    'postgresql+psycopg2://postgres:1@localhost:5432/coffee_shop'
)
db = SQLAlchemy(app)
app.secret_key = 'coffee-shop-dev-key'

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

@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username')
    password = request.form.get('password')
    if not username or not password:
        return jsonify({'error': 'Заполните все поля'}), 400
    existing_user = User.query.filter_by(username=username).first()
    if existing_user:
        return jsonify({'error': 'Такой логин уже существует'}), 409
    hashed_password = generate_password_hash(password)
    new_user = User(
        username=username,
        password=hashed_password,
        role='user'
    )
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message': 'Регистрация успешна'}), 201

@app.route('/registration')
def registration():
    return render_template('registration.html')

@app.route('/authorize', methods=['POST'])
def authorize():
    username = request.form.get('username')
    password = request.form.get('password')
    user = User.query.filter_by(username=username).first()
    if user and check_password_hash(user.password, password):
        session['user_id'] = user.id
        session['role'] = user.role
        return jsonify({
            'message': 'Авторизация успешна',
            'role': user.role
        })
    return jsonify({
        'error': 'Неверный логин или пароль'
    }), 401

@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')

@app.route('/', methods=['GET'])
def catalog():
    coffees = Coffee.query.all()
    result = []
    for coffee in coffees:
        result.append({
            'id': coffee.id,
            'name': coffee.name,
            'description': coffee.description,
            'price': float(coffee.price)
        })
    return render_template(
        'index.html',
        coffees=result,
        role=session.get('role')
    )

@app.route('/coffee', methods=['POST'])
def add_coffee():
    if session.get('role') != 'admin':
        return jsonify({'error': 'Недостаточно прав'}), 403
    name = request.form.get('name')
    description = request.form.get('description')
    price = request.form.get('price')
    if not name or not price:
        return jsonify({'error': 'Заполните название и цену'}), 400
    try:
        price = float(price)
        if price <= 0:
            return jsonify({'error': 'Цена должна быть больше нуля'}), 400
    except ValueError:
        return jsonify({'error': 'Некорректная цена'}), 400
    new_coffee = Coffee(
        name=name,
        description=description,
        price=price
    )
    db.session.add(new_coffee)
    db.session.commit()
    return jsonify({'message': 'Кофе добавлен'}), 201

with app.app_context():
    try:
        db.session.execute(db.text('SELECT 1'))
        print('Подключение к PostgreSQL успешно!')
    except Exception as e:
        print('Ошибка подключения:', e)

if __name__ == '__main__':
    app.run(debug=True)