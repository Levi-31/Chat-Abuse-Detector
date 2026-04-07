from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit
from trie import Trie
from abuse_words import ABUSE_WORDS

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")   # ✅ MUST be before decorators

# Build Trie
trie = Trie()
for word in ABUSE_WORDS:
    trie.insert(word)

users = {}

@app.route('/')
def index():
    return render_template('index.html')


@socketio.on('join')
def handle_join(username):
    users[request.sid] = username
    emit('message', f"{username} joined the chat", broadcast=True)


@socketio.on('message')
def handle_message(msg):
    username = users.get(request.sid, "Anonymous")

    filtered_msg = trie.mask_text(msg)

    emit('message', {
        "user": username,
        "text": filtered_msg
    }, broadcast=True)


if __name__ == '__main__':
    socketio.run(app, debug=True)