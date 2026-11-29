# imports
from flask import Flask, render_template, request, session, redirect, jsonify
from flask_session import Session # for tracking if users are logged in
from cs50 import SQL # for db
import bcrypt # for password hashing

# configure app
app = Flask(__name__)

#configure session
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# connect database
db = SQL('sqlite:///database/users.db')


@app.route('/')
def index():
    return render_template('home.html')


## ensure difficulty is an int between 1 and 3 inclusive
def validate_difficulty(difficulty):
    if not difficulty:
        difficulty = 1
    else:
        difficulty = int(difficulty)
    if difficulty > 3:
        difficulty = 3
    elif difficulty < 1:
        difficulty = 1
    return difficulty


# quiz of random questions of select difficulty
@app.route('/random_question')
def random_question():
    difficulty = request.args.get('difficulty')
    difficulty = validate_difficulty(difficulty)
    user_id = db.execute('SELECT user_id FROM users WHERE username = ?', session.get('username'))
    if user_id:
        user_id = user_id[0]['user_id']
    return render_template('random_question.html', difficulty=difficulty, user_id=user_id)


# let js update users top streaks if they are logged in
@app.route('/update_top_streak', methods=['POST'])
def update_top_streak():
    data = request.get_json()
    user_id = data.get('user_id')
    new_top_streak = data.get('new_top_streak')
    # only update if there is a user logged in
    updated = False
    if user_id:
        if db.execute('UPDATE users SET top_streak = ? WHERE user_id = ?', new_top_streak, user_id):
            updated = True

    return jsonify({
        'message': 'Data recived',
        'user_id': user_id,
        'new_top_streak': new_top_streak,
        'updated': updated
    })


# let js update users streaks if they are logged in
@app.route('/update_streak', methods=['POST'])
def update_streak():
    data = request.get_json()
    user_id = data.get('user_id')
    new_streak = data.get('new_streak')
    # only update if there is a user logged in
    updated = False
    if user_id:
        if db.execute('UPDATE users SET streak = ? WHERE user_id = ?', new_streak, user_id):
            updated = True

    return jsonify({
        'message': 'Data recived',
        'user_id': user_id,
        'new_streak': new_streak,
        'updated': updated
    })


# let js access users stored streak/top streak
@app.route('/check_streak_info')
def check_streak_info():
    user_id = request.args.get('user_id')
    if user_id:
        user_info = db.execute('SELECT * FROM users WHERE user_id = ?', user_id)
        if user_info:
            user_info = user_info[0]
            return jsonify({
                'message': 'valid user',
                'user_id': user_id,
                'top_streak': user_info['top_streak'],
                'streak': user_info['streak']
            })
    return jsonify({
        'message': 'no valid user'
    })




@app.route('/question_by_group')
def question_by_group():
    group_name = request.args.get('group')
    difficulty = request.args.get('difficulty')
    difficulty = validate_difficulty(difficulty)
    return render_template('question_by_group.html', group_name=group_name, difficulty=difficulty, user_id=session.get('user_id'))


@app.route('/account', methods=['GET', 'POST'])
def account():
    if request.method == 'GET':
        # show user account info if logged in
        user_id = session.get('user_id')
        if user_id:
            # get users info
            user_info = db.execute('SELECT * FROM users WHERE user_id = ?', user_id)
            if not user_info:
                return redirect('/logout')
            user_info = user_info[0]
            return render_template('account_info.html', user_info=user_info)
        # ask user to create account/login
        return render_template('login.html')
    # else user has tried to login/register
    username = request.form.get('username')
    password_plaintext = request.form.get('password')
    if (not username) or (not password_plaintext):
        return render_template('error.html', message='Please enter password and username')
    user = db.execute('SELECT * FROM users WHERE username = ?', username)
    if user:
        user = user[0]
        # account already exists
        password_hash = user['password_hash']
        if not bcrypt.checkpw(password_plaintext.encode("utf-8"), password_hash):
            return render_template('error.html', message='Account exists and password is incorrect.')
        # password is correct
        # store in session
        session['user_id'] = user['user_id']
        return redirect('/account')
    # make new account
    password_hash = bcrypt.hashpw(password=password_plaintext.encode("utf-8"), salt=bcrypt.gensalt())
    success = db.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', username, password_hash)
    if success:
        session['user_id'] = success[0]['user_id']
        return redirect('/account')
    return render_template('error.html', message='Could not create account.')


@app.route('/logout')
def logout():
    session.clear()
    return render_template('success.html', message='Logged out')


            