# PRINCE CHAT - ONLINE VERSION - CORRECTED - NO EVENTLET ERROR
# By D Prince KE - Mtwana
# Real Video Call + Audio Call + Chat + Friends + Language Exchange

from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit, join_room
import datetime
import random
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'prince-chat-2026-online'

# FIX: Use threading mode, NOT eventlet - works with Python 3.12
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")

users_online = {}
rooms = {
    'World Chat': 'Everyone in the world!',
    'Kenya - Mtwana': 'People from Mtwana & Kenya',
    'Language Exchange': 'Teach each other languages!',
    'Trading - Gold': 'Gold Traders',
    'Gaming - CODM': 'CODM Gamers',
    'Make Friends': 'Make New Friends!',
    'Biashara': 'Business & Money',
}
messages_history = {r: [] for r in rooms}

@app.route('/')
def index():
    return render_template('index.html', rooms=rooms)

@socketio.on('join')
def on_join(data):
    username = data.get('username', 'Guest')
    room = data.get('room', 'World Chat')
    avatar = data.get('avatar', '😎')
    country = data.get('country', 'Kenya')
    my_lang = data.get('my_lang', 'Swahili')
    learn_lang = data.get('learn_lang', 'English')
    join_room(room)
    users_online[request.sid] = {'name': username, 'room': room, 'avatar': avatar, 'country': country, 'my_lang': my_lang, 'learn_lang': learn_lang}
    emit('message', {'user': 'PRINCE BOT', 'avatar': '👑', 'msg': f'{avatar} {username} from {country} joined! Speaks {my_lang}, wants to learn {learn_lang}! Welcome!', 'time': datetime.datetime.now().strftime('%H:%M'), 'system': True}, room=room)
    emit('history', messages_history.get(room, [])[-30:])
    online_list = [{'name': u['name'], 'avatar': u['avatar'], 'country': u['country'], 'my_lang': u['my_lang'], 'learn_lang': u['learn_lang'], 'sid': sid} for sid, u in users_online.items() if u['room'] == room]
    emit('online_list', online_list, room=room)
    emit('online_count', {'count': len(online_list)}, room=room)

@socketio.on('send_message')
def handle_msg(data):
    user = users_online.get(request.sid, {'name': 'Guest', 'avatar': '😎'})
    room = user['room']
    msg = data.get('msg', '').strip()
    if not msg:
        return
    message = {'user': user['name'], 'avatar': user['avatar'], 'msg': msg, 'time': datetime.datetime.now().strftime('%H:%M'), 'country': user.get('country','')}
    messages_history[room].append(message)
    if len(messages_history[room]) > 100:
        messages_history[room] = messages_history[room][-100:]
    emit('message', message, room=room)
    if 'prince' in msg.lower() or '@prince' in msg.lower():
        bot_msg = {'user': 'PRINCE AI LADY', 'avatar': '💃', 'msg': random.choice(["Hi my boss! I am Prince AI Lady! What language do you want to learn?", "Welcome to Prince Chat! Click any person to Video Call them FREE!", "Do you want new friends? Go to Make Friends room!"]), 'time': datetime.datetime.now().strftime('%H:%M'), 'is_bot': True}
        emit('message', bot_msg, room=room)

@socketio.on('call_user')
def call_user(data):
    caller = users_online.get(request.sid, {})
    emit('incoming_call', {'from_sid': request.sid, 'from_name': caller.get('name','Someone'), 'from_avatar': caller.get('avatar','😎'), 'type': data.get('type','video')}, room=data.get('target_sid'))

@socketio.on('accept_call')
def accept_call(data):
    emit('call_accepted', {'from_sid': request.sid}, room=data.get('caller_sid'))

@socketio.on('reject_call')
def reject_call(data):
    emit('call_rejected', {}, room=data.get('caller_sid'))

@socketio.on('call_signal')
def call_signal(data):
    emit('call_signal', {'from_sid': request.sid, 'signal': data.get('signal')}, room=data.get('target_sid'))

@socketio.on('end_call')
def end_call(data):
    if data.get('target_sid'):
        emit('call_ended', {}, room=data.get('target_sid'))

@socketio.on('typing')
def typing(data):
    user = users_online.get(request.sid, {'name': 'Someone'})
    emit('typing', {'user': user['name']}, room=user['room'], include_self=False)

@socketio.on('disconnect')
def disc():
    user = users_online.pop(request.sid, None)
    if user:
        emit('message', {'user': 'PRINCE BOT', 'avatar': '👑', 'msg': f"{user['name']} left. Bye!", 'time': datetime.datetime.now().strftime('%H:%M'), 'system': True}, room=user['room'])

if __name__ == '__main__':
    print("PRINCE CHAT ONLINE - STARTING!")
    print("Open: http://localhost:5000")
    port = int(os.environ.get("PORT", 5000))
    socketio.run(app, host='0.0.0.0', port=port, debug=True, allow_unsafe_werkzeug=True)
