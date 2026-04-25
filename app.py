from flask import Flask, render_template_string, request

from flask import Flask, render_template_string, request

app = Flask(__name__)

# Temporary list to store notes (in memory)
notes = []

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>My Stickies 💡</title>
    <style>
        body {
            font-family: 'Segoe UI', Arial, sans-serif;
            background: #0f172a;
            color: #e2e8f0;
            margin: 20px;
        }
        h1 {
            color: #fbbf24;
        }
        textarea {
            width: 100%;
            height: 80px;
            border-radius: 6px;
            border: 1px solid #475569;
            padding: 8px;
            background: #1e293b;
            color: white;
        }
        button {
            margin-top: 8px;
            padding: 8px 16px;
            background: #fbbf24;
            color: #0f172a;
            border: none;
            border-radius: 4px;
            font-weight: bold;
        }
        button:hover {
            background: #f59e0b;
        }
        .note {
            margin: 10px 0;
            padding: 10px;
            background: #1e293b;
            border-left: 4px solid #fbbf24;
            border-radius: 4px;
            color: white;
        }
    </style>
</head>
<body>
    <h1>My Stickies 💡</h1>

    <form method="POST">
        <textarea name="note_text" placeholder="Type your note here..." required></textarea><br>
        <button type="submit">Add Note</button>
    </form>

    <h2>Your Stickies</h2>
    {% if notes %}
        {% for n in notes %}
            <div class="note">{{ n }}</div>
        {% endfor %}
    {% else %}
        <p>No stickies yet. Add one above!</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        note = request.form["note_text"].strip()
        if note:
            notes.append(note)
    return render_template_string(HTML_TEMPLATE, notes=notes)

if __name__ == "__main__":
    app.run(debug=True)