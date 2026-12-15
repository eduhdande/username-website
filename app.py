import os, json
from flask import Flask, request, render_template_string

app = Flask(__name__)

OWNER_PASSWORD = "admin123"
FILE = "usernames.json"

# --- BACKEND: Save / Load ---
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

# --- FRONTEND: Create Username Page ---
HOME = """
<h1>Create Username</h1>
<form action="/create-username" method="post">
  <input name="username" placeholder="Type your username" required>
  <button>CREATE</button>
</form>
"""

@app.route('/')
def home():
    return render_template_string(HOME)

# --- RELAY + BACKEND: POST /create-username ---
@app.route('/create-username', methods=['POST'])
def create_username():
    username = request.form.get('username', '').strip()
    if not username:
        return "Please type a username. <a href='/'>Go back</a>"
    users = load_users()
    # Check if exists
    for u in users:
        if u['username'] == username:
            return f"<h1>Username '{username}' already taken!</h1><a href='/'>Try another</a>"
    # Save with date/time
    from datetime import datetime
    users.append({"username": username, "time": datetime.now().strftime("%Y-%m-%d %H:%M")})
    save_users(users)
    # User sees ONLY his own
    return f"<h1>Welcome, {username}</h1><p>Your username is saved. You see ONLY your own.</p><a href='/'>Go home</a>"

# --- OWNER PAGE: Hidden, not linked from home ---
@app.route('/owner-secret', methods=['GET', 'POST'])
def owner():
    if request.method == 'POST':
        if request.form.get('password', '') != OWNER_PASSWORD:
            return "<h1>Access Denied</h1><a href='/owner-secret'>Try again</a>"
        users = load_users()
        rows = "".join([f"<tr><td>{u['username']}</td><td>{u['time']}</td></tr>" for u in users]) or "<tr><td>No usernames yet</td></tr>"
        return f"<h1>OWNER - All Usernames ({len(users)})</h1><table border='1'><tr><th>Username</th><th>Time</th></tr>{rows}</table><br><a href='/'>Back</a>"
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