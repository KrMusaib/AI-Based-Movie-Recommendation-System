"""
AI Movie Recommendation Engine
Uses Content-Based Filtering with CountVectorizer and Cosine Similarity.

Algorithm:
1. Load movie data (genres, keywords, overview, cast, director)
2. Combine features into a single "tag" string per movie
3. Vectorize tags using CountVectorizer (Bag of Words)
4. Compute cosine similarity matrix between all movies
5. For a given movie, return top-N most similar movies
"""

import json
import os
import difflib
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class MovieRecommender:
    """Content-based movie recommendation engine using cosine similarity."""

    def __init__(self, data_path=None):
        """Initialize the recommender with movie data."""
        if data_path is None:
            data_path = os.path.join(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                "data",
                "movies.json",
            )

        self.movies = self._load_data(data_path)
        self.movie_titles = [m["title"] for m in self.movies]
        self.movie_titles_lower = [t.lower() for t in self.movie_titles]
        self.similarity_matrix = None
        self._build_model()

    def _load_data(self, data_path):
        """Load movie data from JSON file."""
        with open(data_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _create_tags(self, movie):
        """
        Create a combined tag string from movie features.
        This is the 'feature engineering' step — we combine all relevant
        textual information into a single string for vectorization.
        """
        # Combine genres
        genres = " ".join(movie.get("genres", []))

        # Combine keywords
        keywords = " ".join(movie.get("keywords", []))

        # Movie overview (plot description)
        overview = movie.get("overview", "")

        # Cast — join with no spaces to treat multi-word names as single tokens
        # e.g., "Leonardo DiCaprio" -> "LeonardoDiCaprio"
        cast = " ".join([name.replace(" ", "") for name in movie.get("cast", [])[:3]])

        # Director name (without spaces)
        director = movie.get("director", "").replace(" ", "")

        # Combine all features into one tag string
        tag = f"{genres} {genres} {keywords} {keywords} {overview} {cast} {director} {director}"
        return tag.lower()

    def _build_model(self):
        """
        Build the recommendation model:
        1. Create tags for each movie
        2. Vectorize using CountVectorizer
        3. Compute cosine similarity matrix
        """
        # Step 1: Create tags for each movie
        tags = [self._create_tags(movie) for movie in self.movies]

        # Step 2: Vectorize the tags
        # max_features limits vocabulary size, stop_words removes common English words
        vectorizer = CountVectorizer(max_features=5000, stop_words="english")
        vectors = vectorizer.fit_transform(tags)

        # Step 3: Compute cosine similarity
        # This creates an NxN matrix where each cell [i][j] represents
        # the similarity between movie i and movie j
        self.similarity_matrix = cosine_similarity(vectors)

        print(f"✅ Model built successfully! {len(self.movies)} movies indexed.")
        print(
            f"   Similarity matrix shape: {self.similarity_matrix.shape}"
        )

    def _find_best_match(self, title):
        """
        Find the best matching movie title using multiple strategies:
        1. Exact match (case-insensitive)
        2. Substring match (user input is contained in a title or vice versa)
        3. Fuzzy match using difflib

        Returns the matched title string or None.
        """
        title_lower = title.lower().strip()

        # Strategy 1: Exact match
        if title_lower in self.movie_titles_lower:
            idx = self.movie_titles_lower.index(title_lower)
            return self.movie_titles[idx]

        # Strategy 2: Substring match — find titles where the query is contained
        # or that are contained in the query
        substring_matches = []
        for i, t in enumerate(self.movie_titles_lower):
            if title_lower in t or t in title_lower:
                substring_matches.append(self.movie_titles[i])

        if len(substring_matches) == 1:
            return substring_matches[0]
        elif len(substring_matches) > 1:
            # Pick the one with the closest length to the query
            substring_matches.sort(key=lambda t: abs(len(t) - len(title)))
            return substring_matches[0]

        # Strategy 3: Fuzzy matching with difflib
        close = difflib.get_close_matches(
            title_lower, self.movie_titles_lower, n=1, cutoff=0.5
        )
        if close:
            idx = self.movie_titles_lower.index(close[0])
            return self.movie_titles[idx]

        return None

    def recommend(self, movie_title, top_n=5):
        """
        Get top-N movie recommendations for a given movie title.

        Args:
            movie_title: Title of the movie to get recommendations for
            top_n: Number of recommendations to return (default: 5)

        Returns:
            List of recommended movie dictionaries, or None if movie not found
        """
        # Find the best matching movie title
        matched_title = self._find_best_match(movie_title)
        if matched_title is None:
            return None

        movie_index = self.movie_titles_lower.index(matched_title.lower())

        # Get similarity scores for this movie with all other movies
        similarity_scores = list(enumerate(self.similarity_matrix[movie_index]))

        # Sort by similarity score in descending order
        similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

        # Skip the first one (it's the movie itself, with similarity = 1.0)
        # Return the next top_n movies
        recommended_indices = [i for i, score in similarity_scores[1 : top_n + 1]]

        recommendations = []
        for idx in recommended_indices:
            movie = self.movies[idx].copy()
            movie["similarity_score"] = round(
                float(self.similarity_matrix[movie_index][idx]), 4
            )
            recommendations.append(movie)

        return recommendations

    def get_all_titles(self):
        """Return all movie titles (for autocomplete)."""
        return sorted(self.movie_titles)

    def search_titles(self, query, limit=10):
        """Search for movie titles matching a query (for autocomplete)."""
        query_lower = query.lower()
        matches = []

        # First: substring matches
        for title in self.movie_titles:
            if query_lower in title.lower():
                matches.append(title)
            if len(matches) >= limit:
                break

        # If no substring matches, try fuzzy matching
        if not matches:
            close = difflib.get_close_matches(
                query_lower, self.movie_titles_lower, n=limit, cutoff=0.4
            )
            for match in close:
                idx = self.movie_titles_lower.index(match)
                matches.append(self.movie_titles[idx])

        return matches

    def get_movie_info(self, title):
        """Get full information about a specific movie (with fuzzy matching)."""
        matched_title = self._find_best_match(title)
        if matched_title is None:
            return None

        for movie in self.movies:
            if movie["title"] == matched_title:
                return movie
        return None


# Quick test when run directly
if __name__ == "__main__":
    print("🎬 Initializing Movie Recommender...")
    recommender = MovieRecommender()

    test_movie = "The Dark Knight"
    print(f"\n🔍 Recommendations for '{test_movie}':")
    recs = recommender.recommend(test_movie)
    if recs:
        for i, rec in enumerate(recs, 1):
            print(
                f"  {i}. {rec['title']} (similarity: {rec['similarity_score']:.4f})"
            )
            print(f"     Genres: {', '.join(rec['genres'])}")
    else:
        print("  Movie not found!")
