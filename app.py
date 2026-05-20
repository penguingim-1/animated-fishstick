from flask import Flask, session, redirect, request, render_template
app = Flask(__name__)
app.secret_key = 'super-secret-key-123'
users = {
    'admin': '12345'}
@app.route('/')
def index():
    if session.get('auth', False):
        username = session.get('username', 'Пользователь')
        return render_template('index.html', username=username)
    else:
        return render_template('index.html')
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if(username in users) and (users[username] == password):
            session['auth'] = True
            session['username'] = username
            return redirect('/')
        else:
            error = 'Неверный логин или пароль'
            return render_template('login.html', error=error)
    return render_template('login.html')
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users:
            error = 'Этот логин занят'
            return render_template('register.html', error=error)
        users[username] = password
        session['auth'] = True
        session['username'] = username
        return redirect('/')
    return render_template('register.html')
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')
if __name__ == '__main__':
    app.run(debug=True, port=3000, host='0.0.0.0')