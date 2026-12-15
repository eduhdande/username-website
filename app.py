import os, json
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

OWNER_PASSWORD = "admin123"
FILE = "usernames.json"

def load_users():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE) as f:
            return json.load(f)
    except:
        return []

def save_users(users):
    with open(FILE, "w") as f:
        json.dump(users, f)

HOME_PAGE = """
<h1>Create Username</h1>
<form action="/create" method="post">
  <input name="username" placeholder="Type your username" required>
  <button>CREATE</button>
</form>
<p>After you create, you will see ONLY your own username.</p>
<p><a href="/admin">Owner Login</a></p>
"""

@app.route('/')
def home():
    return render_template_string(HOME_PAGE)

@app.route('/create', methods=['POST'])
def create():
    username = request.form.get('username', '').strip()
    if not username:
        return "Please type a username. <a href='/'>Go back</a>"
    users = load_users()
    if username in users:
        return f"<h1>Username '{username}' already taken!</h1><p>Try another one.</p><a href='/'>Go back</a>"
    users.append(username)
    save_users(users)
    return f"<h1>Success!</h1><p>Your username is: <b>{username}</b></p><p>You see ONLY your own username.</p><a href='/'>Create another</a>"

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        password = request.form.get('password', '')
        if password != OWNER_PASSWORD:
            return "<h1>Access Denied</h1><a href='/admin'>Try again</a>"
        users = load_users()
        list_html = "".join([f"<li>{u}</li>" for u in users]) or "<li>No usernames yet</li>"
        return f"<h1>OWNER PAGE - All Usernames ({len(users)})</h1><ul>{list_html}</ul><a href='/'>Back to Home</a>"
    return """
    <h1>Owner Login</h1>
    <form method="post">
      <input type="password" name="password" placeholder="Owner password" required>
      <button>LOGIN</button>
    </form>
    """

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)