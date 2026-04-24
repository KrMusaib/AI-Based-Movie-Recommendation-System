"""
Flask Web Application for AI Movie Recommendation System.

Routes:
    GET  /              - Main page
    POST /api/recommend - Get movie recommendations
    GET  /api/movies    - Get all movie titles (for autocomplete)
    GET  /api/search    - Search movie titles
"""

import os
import requests
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from model.recommender import MovieRecommender

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Initialize the recommendation engine
print("🎬 Loading Movie Recommendation Engine...")
recommender = MovieRecommender()
print("✅ Ready to serve recommendations!\n")

# TMDB Image CDN (no API key needed — poster paths are stored in movies.json)
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"


def get_poster_url(movie):
    """
    Get the full poster URL for a movie.
    Uses the poster_path stored in movies.json with TMDB's public image CDN.
    """
    poster_path = movie.get("poster_path", "")
    if poster_path:
        return f"{TMDB_IMAGE_BASE}{poster_path}"
    return None


# ─────────────────────────────────────────────
#  Routes
# ─────────────────────────────────────────────


@app.route("/")
def index():
    """Serve the main page."""
    return render_template("index.html")


@app.route("/api/recommend", methods=["POST"])
def recommend():
    """
    Get movie recommendations.

    Request JSON:
        { "title": "The Dark Knight" }

    Response JSON:
        {
            "success": true,
            "movie": { ... },
            "recommendations": [ ... ]
        }
    """
    data = request.get_json()
    title = data.get("title", "").strip()

    if not title:
        return jsonify({"success": False, "error": "Please enter a movie title"}), 400

    # Get the selected movie info
    movie_info = recommender.get_movie_info(title)
    if not movie_info:
        return jsonify(
            {"success": False, "error": f"Movie '{title}' not found in our database"}
        ), 404

    # Get recommendations
    recommendations = recommender.recommend(title, top_n=5)

    # Add poster URLs for all movies
    movie_info_with_poster = movie_info.copy()
    movie_info_with_poster["poster"] = get_poster_url(movie_info)

    recs_with_posters = []
    for rec in recommendations:
        rec_copy = rec.copy()
        rec_copy["poster"] = get_poster_url(rec)
        recs_with_posters.append(rec_copy)

    return jsonify(
        {
            "success": True,
            "movie": movie_info_with_poster,
            "recommendations": recs_with_posters,
        }
    )


@app.route("/api/movies", methods=["GET"])
def get_movies():
    """Get all movie titles for autocomplete."""
    return jsonify({"titles": recommender.get_all_titles()})


@app.route("/api/search", methods=["GET"])
def search_movies():
    """Search movie titles for autocomplete."""
    query = request.args.get("q", "").strip()
    if not query:
        return jsonify({"results": []})

    results = recommender.search_titles(query, limit=8)
    return jsonify({"results": results})


# ─────────────────────────────────────────────
#  Run the app
# ─────────────────────────────────────────────

if __name__ == "__main__":
    app.run(debug=True, port=5000)
