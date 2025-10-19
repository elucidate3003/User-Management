from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory user storage
users = {}
user_id_counter = 1

@app.route('/api/v1/users', methods=['POST'])
def create_user():
    global user_id_counter
    data = request.json
    if 'username' not in data or 'email' not in data or 'password' not in data:
        return jsonify({"code": 400, "data": None, "msg": "Missing parameters"}), 400
    
    user_id = user_id_counter
    users[user_id] = {'username': data['username'], 'email': data['email']}
    user_id_counter += 1
    return jsonify({"code": 200, "data": {"id": user_id, "username": data['username']}, "msg": "success"})

@app.route('/api/v1/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify({"code": 200, "data": {"id": user_id, "username": user['username'], "email": user['email']}, "msg": "success"})
    return jsonify({"code": 404, "data": None, "msg": "User not found"}), 404

@app.route('/api/v1/users/<int:user_id>', methods=['PUT'])
def update_user_email(user_id):
    user = users.get(user_id)
    if not user:
        return jsonify({"code": 404, "data": None, "msg": "User not found"}), 404

    data = request.json
    if 'email' not in data:
        return jsonify({"code": 400, "data": None, "msg": "Missing email parameter"}), 400

    user['email'] = data['email']
    return jsonify({"code": 200, "data": None, "msg": "success"})

@app.route('/api/v1/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id in users:
        del users[user_id]
        return jsonify({"code": 200, "data": None, "msg": "success"})
    return jsonify({"code": 404, "data": None, "msg": "User not found"}), 404

@app.route('/api/v1/users', methods=['GET'])
def batch_query_users():
    page = int(request.args.get('page', 1))
    size = int(request.args.get('size', 10))
    keyword = request.args.get('keyword', '')

    filtered_users = {uid: user for uid, user in users.items() if keyword in user['username']}
    total = len(filtered_users)
    paginated_users = dict(list(filtered_users.items())[size * (page - 1): size * page])

    return jsonify({"code": 200, "data": {"total": total, "list": [{"id": uid, "username": user['username']} for uid, user in paginated_users.items()]}, "msg": "success"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
