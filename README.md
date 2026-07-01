# **Top Movies**

A simple and elegant Flask web application that allows users to search for movies, add them to a personal list, rate them, write reviews, and display a custom Top 10 based on personal ratings. The project integrates with the **TMDB API** to fetch movie data and uses **SQLite** for local storage.

---

## **Features**

- **Movie Search** - Search for any movie using the TMDB API and select the correct result from a clean list.

- **Movie Details Import** - Automatically fetch title, year, description, and poster image from TMDB.

- **Personal Ratings & Reviews** - Rate movies using a star‑based dropdown and write short reviews.

- **Top 10 Ranking** - Movies are sorted by user rating, generating a personal Top 10 list.

- **Responsive UI** - Styled with Bootstrap 5 for a clean and modern interface.

---

## **How It Works**

1. **Search a movie** by title.  
2. **Select the correct result** from TMDB’s search list.  
3. The movie is added to the database with default values.  
4. **Edit the movie** to assign a rating and write a review.  
5. The homepage displays your **Top 10**, ordered by rating.  
6. Each movie card shows:
   - Poster image  
   - Ranking  
   - Rating (number + star)  
   - Review  
   - Overview  

---

## **Tech Stack**

- **Flask** – Web framework  
- **Flask-WTF** – Form handling  
- **Bootstrap 5** – UI styling  
- **SQLAlchemy** – ORM  
- **SQLite** – Local database  
- **TMDB API** – External movie data source  

---

## **Project Structure**

- **Home Page** – Displays the Top 10 movies  
- **Add Page** – Search and select movies  
- **Edit Page** – Update rating and review  
- **Delete Route** – Remove movies from the list  

---

## **Environment Variables**

The project requires:

- `SECRET_KEY` – Flask session key  
- `TMDB_TOKEN` – TMDB v4 API Bearer token  

---

## **Why This Project**

This application is a great introduction to:

- Working with external APIs  
- Managing databases with SQLAlchemy  
- Building dynamic pages with Flask  
- Creating clean UI layouts with Bootstrap  
- Structuring CRUD operations in a real web app