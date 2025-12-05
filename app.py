from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_socketio import SocketIO, emit

app = Flask(__name__)
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Users(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)

class Threads(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    incident = db.Column(db.String(100), nullable=False)

class Messages(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(255), nullable=False)
    id_user = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    id_threads = db.Column(db.Integer, db.ForeignKey('threads.id'), nullable=False)

# Users
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or not 'name' in data or not 'email' in data:
        return jsonify({'message': 'Missing data'}), 400
    new_user = Users(name=data['name'], email=data['email'])
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message': 'New user created!'}), 201

@app.route('/users', methods=['GET'])
def get_all_users():
    users = Users.query.all()
    output = []
    for user in users:
        user_data = {}
        user_data['id'] = user.id
        user_data['name'] = user.name
        user_data['email'] = user.email
        output.append(user_data)
    return jsonify({'users': output})

@app.route('/users/<user_id>', methods=['GET'])
def get_one_user(user_id):
    user = Users.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({'message': 'No user found!'}), 404
    user_data = {}
    user_data['id'] = user.id
    user_data['name'] = user.name
    user_data['email'] = user.email
    return jsonify({'user': user_data})

@app.route('/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    user = Users.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({'message': 'No user found!'}), 404
    data = request.get_json()
    if not data or not 'name' in data or not 'email' in data:
        return jsonify({'message': 'Missing data'}), 400
    user.name = data['name']
    user.email = data['email']
    db.session.commit()
    return jsonify({'message': 'The user has been updated!'})

@app.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = Users.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({'message': 'No user found!'}), 404
    db.session.delete(user)
    db.session.commit()
    return jsonify({'message': 'The user has been deleted!'})

# Threads
@app.route('/threads', methods=['POST'])
def create_thread():
    data = request.get_json()
    if not data or not 'incident' in data:
        return jsonify({'message': 'Missing data'}), 400
    new_thread = Threads(incident=data['incident'])
    db.session.add(new_thread)
    db.session.commit()
    return jsonify({'message': 'New thread created!'}), 201

@app.route('/threads', methods=['GET'])
def get_all_threads():
    threads = Threads.query.all()
    output = []
    for thread in threads:
        thread_data = {}
        thread_data['id'] = thread.id
        thread_data['incident'] = thread.incident
        output.append(thread_data)
    return jsonify({'threads': output})

@app.route('/threads/<thread_id>', methods=['GET'])
def get_one_thread(thread_id):
    thread = Threads.query.filter_by(id=thread_id).first()
    if not thread:
        return jsonify({'message': 'No thread found!'}), 404
    thread_data = {}
    thread_data['id'] = thread.id
    thread_data['incident'] = thread.incident
    return jsonify({'thread': thread_data})

@app.route('/threads/<thread_id>', methods=['PUT'])
def update_thread(thread_id):
    thread = Threads.query.filter_by(id=thread_id).first()
    if not thread:
        return jsonify({'message': 'No thread found!'}), 404
    data = request.get_json()
    if not data or not 'incident' in data:
        return jsonify({'message': 'Missing data'}), 400
    thread.incident = data['incident']
    db.session.commit()
    return jsonify({'message': 'The thread has been updated!'})

@app.route('/threads/<thread_id>', methods=['DELETE'])
def delete_thread(thread_id):
    thread = Threads.query.filter_by(id=thread_id).first()
    if not thread:
        return jsonify({'message': 'No thread found!'}), 404
    db.session.delete(thread)
    db.session.commit()
    return jsonify({'message': 'The thread has been deleted!'})

# Messages
@app.route('/messages', methods=['POST'])
def create_message():
    data = request.get_json()
    if not data or not 'content' in data or not 'id_user' in data or not 'id_threads' in data:
        return jsonify({'message': 'Missing data'}), 400
    new_message = Messages(content=data['content'], id_user=data['id_user'], id_threads=data['id_threads'])
    db.session.add(new_message)
    db.session.commit()
    return jsonify({'message': 'New message created!'}), 201

@app.route('/messages', methods=['GET'])
def get_all_messages():
    messages = Messages.query.all()
    output = []
    for message in messages:
        message_data = {}
        message_data['id'] = message.id
        message_data['content'] = message.content
        message_data['id_user'] = message.id_user
        message_data['id_threads'] = message.id_threads
        output.append(message_data)
    return jsonify({'messages': output})

@app.route('/messages/<message_id>', methods=['GET'])
def get_one_message(message_id):
    message = Messages.query.filter_by(id=message_id).first()
    if not message:
        return jsonify({'message': 'No message found!'}), 404
    message_data = {}
    message_data['id'] = message.id
    message_data['content'] = message.content
    message_data['id_user'] = message.id_user
    message_data['id_threads'] = message.id_threads
    return jsonify({'message': message_data})

@app.route('/messages/<message_id>', methods=['PUT'])
def update_message(message_id):
    message = Messages.query.filter_by(id=message_id).first()
    if not message:
        return jsonify({'message': 'No message found!'}), 404
    data = request.get_json()
    if not data or not 'content' in data or not 'id_user' in data or not 'id_threads' in data:
        return jsonify({'message': 'Missing data'}), 400
    message.content = data['content']
    message.id_user = data['id_user']
    message.id_threads = data['id_threads']
    db.session.commit()
    return jsonify({'message': 'The message has been updated!'})

@app.route('/messages/<message_id>', methods=['DELETE'])
def delete_message(message_id):
    message = Messages.query.filter_by(id=message_id).first()
    if not message:
        return jsonify({'message': 'No message found!'}), 404
    db.session.delete(message)
    db.session.commit()
    return jsonify({'message': 'The message has been deleted!'})


@socketio.on('connect')
def handle_connect():
    print('Client connected')
    emit('response', {'data': 'Connected'})

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')

@socketio.on('message')
def handle_message(data):
    print('received message: ' + str(data))
    emit('response', {'data': data}, broadcast=True)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    socketio.run(app, debug=True)
