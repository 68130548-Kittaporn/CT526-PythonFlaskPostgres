from flask import Flask, render_template
from config import get_all_movies
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/movie")
def movie():
    movies = get_all_movies()
    return render_template("movie.html",movies=movies)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')