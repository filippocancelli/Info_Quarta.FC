import random
from flask import Flask, render_template, request

app = Flask(__name__)

voci_menu = ["home", "giochi", "settings"]

canzoni_travis = {
    "sicko mode": "Sun is down, freezin' cold, that's how we already know winter's here...",
    "goosebumps": "I get those goosebumps every time, yeah, you come around, yeah...",
    "fe!n": "Just come outside for the night, take your time, get your light...",
    "antidote": "Don't you open up that window, don't you let out that antidote...",
    "highest in the room": "I got room in my fumes, she fill my mind up with ideas..."
}

canzoni_carti = {
    "magnolia": "In New York I Milly Rock, hide it in my sock...",
    "sky": "Wake up, it's the first of the month, I brush my teeth and count up...",
    "stop breathing": "I take my shirt off and all the hoes stop breathin'...",
    "shoota": "Now is my time, now is my time, yeah, I'm on my grind...",
    "long time": "No cap and gown I ain't go to class, I'd rather die before I come in last..."
}

@app.route("/")
def home():
    return render_template("home.html", pagine=voci_menu)

@app.route("/giochi")
def giochi():
    return render_template("giochi.html", pagine=voci_menu)

@app.route("/indovina-il-titolo", methods= ["GET", "POST"])
def titolo():
    return render_template("indovina-il-titolo.html",pagine=voci_menu,)

@app.route("/settings")
def settings():
    return render_template("settings.html", pagine=voci_menu)

@app.route("/indovina-il-titolo", methods= ["GET", "POST"])
def album():
    return render_template("indovina-l-album.html",pagine=voci_menu,)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)