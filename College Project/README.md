# 🎬 CineAI — AI-Based Movie Recommendation System

An intelligent movie recommendation system that uses **Content-Based Filtering** with **Cosine Similarity** to suggest movies based on your preferences.

## 🧠 How the AI Works

1. **Feature Engineering** — Combines genres, keywords, plot synopsis, cast & director into unified feature vectors
2. **Vectorization** — Uses `CountVectorizer` (Bag of Words) to convert text features into numerical vectors
3. **Cosine Similarity** — Computes similarity scores between all movie pairs using cosine distance
4. **Top-N Selection** — Returns the most similar movies as recommendations

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend | Python 3, Flask |
| ML/AI | Scikit-learn (CountVectorizer + Cosine Similarity) |
| Dataset | Curated collection of 80+ popular movies |
| Frontend | HTML, CSS, JavaScript |
| Posters | TMDB API (optional) |

## 🚀 Setup & Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. (Optional) Add TMDB API Key for Movie Posters
Get a free key from [themoviedb.org](https://www.themoviedb.org/settings/api), then edit `.env`:
```
TMDB_API_KEY=your_api_key_here
```

### 3. Run the Application
```bash
python app.py
```

### 4. Open in Browser
Navigate to [http://localhost:5000](http://localhost:5000)

## 📁 Project Structure

```
├── app.py                  # Flask web application
├── model/
│   └── recommender.py      # ML recommendation engine
├── data/
│   └── movies.json         # Movie dataset (80+ movies)
├── static/
│   ├── css/style.css       # UI styles (dark theme + glassmorphism)
│   └── js/main.js          # Frontend interactions
├── templates/
│   └── index.html          # Main page template
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables
└── README.md               # This file
```

## 📊 Algorithm Details

### Content-Based Filtering
This system uses content-based filtering, which recommends items similar to what the user likes. For each movie, we create a "tag" by combining:
- **Genres** (weighted 2x)
- **Keywords** (weighted 2x)
- **Plot Overview**
- **Top 3 Cast Members**
- **Director** (weighted 2x)

### Cosine Similarity
Cosine similarity measures the cosine of the angle between two vectors. A value of 1 means identical, 0 means completely different:

```
similarity = cos(θ) = (A · B) / (||A|| × ||B||)
```

## 👨‍💻 Author
College Project — AI-Based Movie Recommendation System
