from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hello from Flask! 👋</h1>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)
# Go into the session2 folder (from the main repo folder; from session1 use: cd ../session2)
cd session2

# Start the web server, then open http://127.0.0.1:8000 (Ctrl+C to stop)
python app.py
@app.route("/about")
def about():
    return "<h1>About</h1><p>Made at Buildathon 2</p><a href='/'>Home</a>"


@app.route("/hello/<name>")
def hello(name):
    return f"<h1>Hello, {name}! 👋</h1><a href='/'>Home</a>"
<!DOCTYPE html>
<html>
<head><title>Guestbook</title></head>
<body>
  <h1>📖 Buildathon Guestbook</h1>
  <p><a href="/about">About</a> · <a href="/hello/Buildathon">Say hello</a></p>
  <p>There are {{ messages|length }} messages.</p>
</body>
</html>
from flask import Flask, render_template

app = Flask(__name__)
messages = []


@app.route("/")
def home():
    return render_template("index.html", messages=messages)
  <form action="/sign" method="post">
    <input name="name" placeholder="Your name" required>
    <textarea name="message" placeholder="Write something nice…" required></textarea>
    <button type="submit">Sign the guestbook</button>
  </form>
from flask import Flask, render_template, request


@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name")
    message = request.form.get("message")
    return f"Got it! {name} says: {message}"
from flask import Flask, render_template, request, redirect


@app.route("/sign", methods=["POST"])
def sign():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()
    if name and message:
        messages.append({"name": name, "message": message})
    return redirect("/")
  <h2>Messages ({{ messages|length }})</h2>
  {% for m in messages|reverse %}
    <p><strong>{{ m.name }}</strong>: {{ m.message }}</p>
  {% else %}
    <p>No messages yet. Be the first!</p>
  {% endfor %}
