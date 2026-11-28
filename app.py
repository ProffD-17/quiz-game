# imports
from flask import Flask, render_template, request, session
from flask_session import Session # for tracking if users are logged in
from cs50 import SQL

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

    return render_template('random_question.html', difficulty=difficulty)


@app.route('/question_by_group')
def question_by_group():
    group_name = request.args.get('group')
    difficulty = request.args.get('difficulty')
    difficulty = validate_difficulty(difficulty)
    return render_template('question_by_group.html', group_name=group_name, difficulty=difficulty)


@app.route('/account', methods=['GET', 'POST'])
def account():
    if request.method == 'GET':
        # show user account info if logged in
        username = session.get('username')
        if username:
            # get users info
            user_info = db.execute('SELECT * FROM users WHERE username = ?', username)
            return render_template('account_info.html', user_info=user_info)
        # ask user to create account/login
        return render_template('login.html')

