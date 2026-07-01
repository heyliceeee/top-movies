from flask import Flask, render_template, redirect, url_for, request
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField
from wtforms.validators import DataRequired
import requests
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__) # create app
app.config['SECRET_KEY'] = os.getenv("SECRET_KEY") # secret key
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///movies.db" # database location
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False # disable tracking
Bootstrap5(app) # bootstrap

class Base(DeclarativeBase):
    pass
class Movie(Base):
    """Movie class"""
    __tablename__ = "movies"
    id: Mapped[int] = mapped_column(Integer, primary_key=True) # primary key
    title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False) # unique
    year: Mapped[int] = mapped_column(Integer, nullable=False) # not null
    description: Mapped[str] = mapped_column(String(1000), nullable=False) # not null
    rating: Mapped[float] = mapped_column(Float, nullable=False) # not null
    ranking: Mapped[int] = mapped_column(Integer, nullable=False) # not null
    review: Mapped[str] = mapped_column(String(1000), nullable=False) # not null
    img_url: Mapped[str] = mapped_column(String(500), nullable=False) # not null
class EditForm(FlaskForm):
    rating = SelectField(
        "Rating",
        choices=[
            ("1", "⭐"),
            ("2", "⭐⭐"),
            ("3", "⭐⭐⭐"),
            ("4", "⭐⭐⭐⭐"),
            ("5", "⭐⭐⭐⭐⭐"),
            ("6", "⭐⭐⭐⭐⭐⭐"),
            ("7", "⭐⭐⭐⭐⭐⭐⭐"),
            ("8", "⭐⭐⭐⭐⭐⭐⭐⭐"),
            ("9", "⭐⭐⭐⭐⭐⭐⭐⭐⭐"),
            ("10", "⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐")
        ],
        validators=[DataRequired()]
    ) # rating
    review = StringField("Your Review", validators=[DataRequired()]) # review
    submit = SubmitField("Save") # save button
class AddForm(FlaskForm):
    title = StringField("Movie Title", validators=[DataRequired()])
    submit = SubmitField("Add Movie")

db = SQLAlchemy(model_class=Base) # create db
db.init_app(app) # initialize db

@app.route("/")
def home():
    result = db.session.execute(db.select(Movie).order_by(Movie.rating.desc())) # select all
    all_movies = result.scalars().all() # convert to list

    for i, movie in enumerate(all_movies): # for each movie
        movie.ranking = i + 1 # set ranking

    db.session.commit() # commit changes

    return render_template("index.html", movies=all_movies) # render template

@app.route("/add", methods=["GET", "POST"])
def add():
    """Add movie to database"""
    form = AddForm() # create form

    if form.validate_on_submit(): # if form is submitted
        movie_title = form.title.data # get title

        response = requests.get(
            "https://api.themoviedb.org/3/search/movie",
            headers={
                "Authorization": f"Bearer {os.getenv('TMDB_TOKEN')}",
                "accept": "application/json"
            },
            params={
                "query": movie_title,
                "include_adult": False,
                "language": "en-US",
                "page": 1
            }
        ) # get movie

        data = response.json() # get results

        if "results" not in data: # if no results
            print("ERRO NA API:", data)
            return render_template("add.html", form=form, error="Filme não encontrado ou API Key inválida.") # render template

        results = data["results"] # get results
        return render_template("select.html", movies=results) # render template
    return render_template("add.html", form=form) # render template

@app.route("/add_movie/<int:movie_id>")
def add_movie(movie_id):
    """Add movie to database"""
    ranking = request.args.get("ranking", 0) # get ranking

    response = requests.get(
        f"https://api.themoviedb.org/3/movie/{movie_id}",
        headers={
            "Authorization": f"Bearer {os.getenv('TMDB_TOKEN')}",
            "accept": "application/json"
        }
    ) # get movie
    data = response.json() # get results

    new_movie = Movie(
        title=data["title"],
        year=int(data["release_date"][:4]),
        description=data["overview"],
        rating=0,
        ranking=int(ranking),
        review="",
        img_url=f"https://image.tmdb.org/t/p/w500{data['poster_path']}"
    ) # create movie

    db.session.add(new_movie) # add movie to db
    db.session.commit() # commit changes

    return redirect(url_for("edit", movie_id=new_movie.id)) # redirect to edit

@app.route("/edit/<int:movie_id>", methods=["GET", "POST"])
def edit(movie_id):
    movie = db.session.get(Movie, movie_id) # get movie
    form = EditForm() # create form

    if form.validate_on_submit(): # if form is submitted
        movie.rating = float(form.rating.data) # convert to float
        movie.review = form.review.data # set review
        db.session.commit() # commit changes
        return redirect(url_for("home")) # redirect to home

    form.rating.data = str(int(movie.rating)) # set rating
    form.review.data = movie.review # set review

    return render_template("edit.html", movie=movie, form=form) # render template

@app.route("/delete/<int:movie_id>")
def delete(movie_id):
    movie = db.session.get(Movie, movie_id) # get movie
    db.session.delete(movie) # delete movie
    db.session.commit() # commit changes
    return redirect(url_for("home")) # redirect to home

if __name__ == '__main__':
    app.run(debug=True)
