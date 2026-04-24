/**
 * CineAI — Frontend Logic
 * Handles search autocomplete, API calls, and UI rendering.
 */

// ─── DOM Elements ───
const searchInput = document.getElementById("movie-search");
const autocompleteDropdown = document.getElementById("autocomplete-dropdown");
const recommendBtn = document.getElementById("recommend-btn");
const selectedMovieSection = document.getElementById("selected-movie-section");
const selectedMovieCard = document.getElementById("selected-movie-card");
const recommendationsSection = document.getElementById(
  "recommendations-section"
);
const movieGrid = document.getElementById("movie-grid");
const loadingOverlay = document.getElementById("loading-overlay");

// ─── State ───
let allMovies = [];
let activeIndex = -1;
let debounceTimer = null;

// ─── Initialize ───
document.addEventListener("DOMContentLoaded", () => {
  fetchAllMovies();
  setupEventListeners();
});

/**
 * Fetch all movie titles for autocomplete
 */
async function fetchAllMovies() {
  try {
    const response = await fetch("/api/movies");
    const data = await response.json();
    allMovies = data.titles || [];
  } catch (error) {
    console.error("Failed to fetch movies:", error);
  }
}

/**
 * Setup all event listeners
 */
function setupEventListeners() {
  // Search input events
  searchInput.addEventListener("input", handleSearchInput);
  searchInput.addEventListener("keydown", handleKeyDown);
  searchInput.addEventListener("focus", () => {
    if (searchInput.value.trim().length > 0) {
      showAutocomplete(searchInput.value.trim());
    }
  });

  // Close dropdown when clicking outside
  document.addEventListener("click", (e) => {
    if (!e.target.closest(".search-container")) {
      hideAutocomplete();
    }
  });

  // Enter key on search
  searchInput.addEventListener("keypress", (e) => {
    if (e.key === "Enter") {
      e.preventDefault();
      hideAutocomplete();
      getRecommendations();
    }
  });
}

/**
 * Handle search input changes with debouncing
 */
function handleSearchInput(e) {
  const query = e.target.value.trim();
  activeIndex = -1;

  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(() => {
    if (query.length > 0) {
      showAutocomplete(query);
    } else {
      hideAutocomplete();
    }
  }, 150);
}

/**
 * Handle keyboard navigation in autocomplete
 */
function handleKeyDown(e) {
  const items = autocompleteDropdown.querySelectorAll(".autocomplete-item");
  if (items.length === 0) return;

  if (e.key === "ArrowDown") {
    e.preventDefault();
    activeIndex = Math.min(activeIndex + 1, items.length - 1);
    updateActiveItem(items);
  } else if (e.key === "ArrowUp") {
    e.preventDefault();
    activeIndex = Math.max(activeIndex - 1, 0);
    updateActiveItem(items);
  } else if (e.key === "Enter" && activeIndex >= 0) {
    e.preventDefault();
    items[activeIndex].click();
  } else if (e.key === "Escape") {
    hideAutocomplete();
  }
}

/**
 * Update active state for keyboard navigation
 */
function updateActiveItem(items) {
  items.forEach((item, i) => {
    item.classList.toggle("active", i === activeIndex);
  });

  // Scroll active item into view
  if (activeIndex >= 0 && items[activeIndex]) {
    items[activeIndex].scrollIntoView({ block: "nearest" });
  }
}

/**
 * Show autocomplete dropdown with matching movies
 */
function showAutocomplete(query) {
  const filtered = allMovies
    .filter((title) => title.toLowerCase().includes(query.toLowerCase()))
    .slice(0, 8);

  if (filtered.length === 0) {
    hideAutocomplete();
    return;
  }

  autocompleteDropdown.innerHTML = filtered
    .map((title) => {
      // Highlight the matching part
      const idx = title.toLowerCase().indexOf(query.toLowerCase());
      const before = title.substring(0, idx);
      const match = title.substring(idx, idx + query.length);
      const after = title.substring(idx + query.length);

      return `
            <div class="autocomplete-item" onclick="selectMovie('${title.replace(/'/g, "\\'")}')">
                <span class="item-icon">🎬</span>
                <span class="item-title">${before}<mark>${match}</mark>${after}</span>
            </div>
        `;
    })
    .join("");

  autocompleteDropdown.classList.add("show");
}

/**
 * Hide the autocomplete dropdown
 */
function hideAutocomplete() {
  autocompleteDropdown.classList.remove("show");
  activeIndex = -1;
}

/**
 * Select a movie from autocomplete
 */
function selectMovie(title) {
  searchInput.value = title;
  hideAutocomplete();
  getRecommendations();
}

/**
 * Quick search from tag buttons
 */
function quickSearch(title) {
  searchInput.value = title;
  getRecommendations();

  // Smooth scroll to search
  document
    .getElementById("search-container")
    .scrollIntoView({ behavior: "smooth", block: "center" });
}

/**
 * Get movie recommendations from the API
 */
async function getRecommendations() {
  const title = searchInput.value.trim();
  if (!title) {
    shakeInput();
    return;
  }

  // Show loading
  loadingOverlay.classList.remove("hide");

  try {
    const response = await fetch("/api/recommend", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title }),
    });

    const data = await response.json();

    if (data.success) {
      renderSelectedMovie(data.movie);
      renderRecommendations(data.recommendations);
    } else {
      alert(data.error || "Movie not found. Please try another title.");
    }
  } catch (error) {
    console.error("Error:", error);
    alert("Something went wrong. Please try again.");
  } finally {
    // Hide loading
    loadingOverlay.classList.add("hide");
  }
}

/**
 * Render the selected movie card
 */
function renderSelectedMovie(movie) {
  const posterHTML = movie.poster
    ? `<img class="selected-poster" src="${movie.poster}" alt="${movie.title}" loading="lazy">`
    : `<div class="selected-poster-placeholder">${movie.title
        .charAt(0)
        .toUpperCase()}</div>`;

  const genresHTML = movie.genres
    .map((g) => `<span class="genre-tag">${g}</span>`)
    .join("");

  selectedMovieCard.innerHTML = `
        ${posterHTML}
        <div class="selected-info">
            <h3 class="selected-title">${movie.title}</h3>
            <p class="selected-director">Directed by ${movie.director}</p>
            <p class="selected-overview">${movie.overview}</p>
            <div class="genre-tags">${genresHTML}</div>
        </div>
    `;

  selectedMovieSection.classList.remove("hide");

  // Scroll to selected movie
  setTimeout(() => {
    selectedMovieSection.scrollIntoView({
      behavior: "smooth",
      block: "start",
    });
  }, 100);
}

/**
 * Render recommendation cards
 */
function renderRecommendations(recommendations) {
  movieGrid.innerHTML = recommendations
    .map((movie, index) => {
      const posterHTML = movie.poster
        ? `<img class="card-poster" src="${movie.poster}" alt="${movie.title}" loading="lazy">`
        : `<div class="card-poster-fallback" style="background: ${getGradient(index)}">${movie.title.charAt(0)}</div>`;

      const similarityPercent = Math.round(movie.similarity_score * 100);
      const genresHTML = movie.genres
        .slice(0, 3)
        .map((g) => `<span class="card-genre">${g}</span>`)
        .join("");

      return `
            <div class="movie-card" style="animation-delay: ${index * 0.1}s">
                <div class="card-poster-container">
                    ${posterHTML}
                    <div class="card-similarity">${similarityPercent}% match</div>
                </div>
                <div class="card-info">
                    <h3 class="card-title">${movie.title}</h3>
                    <p class="card-director">🎬 ${movie.director}</p>
                    <div class="card-genres">${genresHTML}</div>
                </div>
            </div>
        `;
    })
    .join("");

  recommendationsSection.classList.remove("hide");
}

/**
 * Get a gradient color based on index (for poster fallbacks)
 */
function getGradient(index) {
  const gradients = [
    "linear-gradient(135deg, #6c5ce7, #a855f7)",
    "linear-gradient(135deg, #06b6d4, #3b82f6)",
    "linear-gradient(135deg, #ec4899, #f43f5e)",
    "linear-gradient(135deg, #f59e0b, #ef4444)",
    "linear-gradient(135deg, #10b981, #06b6d4)",
  ];
  return gradients[index % gradients.length];
}

/**
 * Shake animation for empty input
 */
function shakeInput() {
  const searchBox = document.querySelector(".search-box");
  searchBox.style.animation = "shake 0.4s ease-in-out";
  setTimeout(() => {
    searchBox.style.animation = "";
  }, 400);
}

// Add shake keyframes dynamically
const style = document.createElement("style");
style.textContent = `
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-8px); }
        75% { transform: translateX(8px); }
    }
`;
document.head.appendChild(style);
