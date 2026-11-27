from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def home():
    return render_template ("provaaura.html")

@app.route("/giochi")
def giochi():
    return render_template ("giochi.html")

@app.route("/settings")
def settings():
    return render_template ("settings.html")


if __name__ == "__main__":
    app.run(debug=True)
    