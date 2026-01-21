from flask import Flask, render_template, request
import pandas as pd
import webbrowser

app = Flask(__name__)

movies = pd.read_csv("movies.csv")

@app.route("/", methods=["GET", "POST"])
def home():
    selected_mood = None
    recommended_movies = []

    if request.method == "POST":
        selected_mood = request.form["mood"]
        recommended_movies = movies[movies["mood"] == selected_mood]["title"].tolist()

    return render_template("index.html", movies=recommended_movies, mood=selected_mood)

if __name__ == "__main__":
    webbrowser.open_new("http://127.0.0.1:5000")
    app.run(debug=True)
