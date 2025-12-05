from flask import Blueprint, jsonify, request
from . import db
from .models import Users, Threads, Messages

api_blueprint = Blueprint('api', __name__)

# Users
@api_blueprint.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or not 'name' in data or not 'email' in data:
        return jsonify({'message': 'Missing data'}), 400
    new_user = Users(name=data['name'], email=data['email'])
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message': 'New user created!'}), 201

@api_blueprint.route('/users', methods=['GET'])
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

@api_blueprint.route('/users/<user_id>', methods=['GET'])
def get_one_user(user_id):
    user = Users.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({'message': 'No user found!'}), 404
    user_data = {}
    user_data['id'] = user.id
    user_data['name'] = user.name
    user_data['email'] = user.email
    return jsonify({'user': user_data})

@api_blueprint.route('/users/<user_id>', methods=['PUT'])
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

@api_blueprint.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = Users.query.filter_by(id=user_id).first()
    if not user:
        return jsonify({'message': 'No user found!'}), 404
    db.session.delete(user)
    db.session.commit()
    return jsonify({'message': 'The user has been deleted!'})

# Threads
@api_blueprint.route('/threads', methods=['POST'])
def create_thread():
    data = request.get_json()
    if not data or not 'incident' in data:
        return jsonify({'message': 'Missing data'}), 400
    new_thread = Threads(incident=data['incident'])
    db.session.add(new_thread)
    db.session.commit()
    return jsonify({'message': 'New thread created!'}), 201

@api_blueprint.route('/threads', methods=['GET'])
def get_all_threads():
    threads = Threads.query.all()
    output = []
    for thread in threads:
        thread_data = {}
        thread_data['id'] = thread.id
        thread_data['incident'] = thread.incident
        output.append(thread_data)
    return jsonify({'threads': output})

@api_blueprint.route('/threads/<thread_id>', methods=['GET'])
def get_one_thread(thread_id):
    thread = Threads.query.filter_by(id=thread_id).first()
    if not thread:
        return jsonify({'message': 'No thread found!'}), 404
    thread_data = {}
    thread_data['id'] = thread.id
    thread_data['incident'] = thread.incident
    return jsonify({'thread': thread_data})

@api_blueprint.route('/threads/<thread_id>', methods=['PUT'])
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

@api_blueprint.route('/threads/<thread_id>', methods=['DELETE'])
def delete_thread(thread_id):
    thread = Threads.query.filter_by(id=thread_id).first()
    if not thread:
        return jsonify({'message': 'No thread found!'}), 404
    db.session.delete(thread)
    db.session.commit()
    return jsonify({'message': 'The thread has been deleted!'})

# Messages
@api_blueprint.route('/messages', methods=['POST'])
def create_message():
    data = request.get_json()
    if not data or not 'content' in data or not 'id_user' in data or not 'id_threads' in data:
        return jsonify({'message': 'Missing data'}), 400
    new_message = Messages(content=data['content'], id_user=data['id_user'], id_threads=data['id_threads'])
    db.session.add(new_message)
    db.session.commit()
    return jsonify({'message': 'New message created!'}), 201

@api_blueprint.route('/messages', methods=['GET'])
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

@api_blueprint.route('/messages/<message_id>', methods=['GET'])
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

@api_blueprint.route('/messages/<message_id>', methods=['PUT'])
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

@api_blueprint.route('/messages/<message_id>', methods=['DELETE'])
def delete_message(message_id):
    message = Messages.query.filter_by(id=message_id).first()
    if not message:
        return jsonify({'message': 'No message found!'}), 404
    db.session.delete(message)
    db.session.commit()
    return jsonify({'message': 'The message has been deleted!'})
