# Movie database (movie : [genres])
movies = {
    "Inception": ["sci-fi", "thriller", "action"],
    "Titanic": ["romance", "drama"],
    "Avengers: Endgame": ["action", "sci-fi", "superhero"],
    "The Dark Knight": ["action", "crime", "thriller"],
    "Interstellar": ["sci-fi", "adventure", "drama"],
    "John Wick": ["action", "thriller"],
    "The Notebook": ["romance", "drama"],
    "Spider-Man: No Way Home": ["action", "superhero", "sci-fi"],
    "Joker": ["drama", "crime", "thriller"],
    "La La Land": ["romance", "music", "drama"],
    "Guardians of the Galaxy": ["sci-fi", "action", "comedy"],
    "Doctor Strange": ["fantasy", "sci-fi", "action"],
    "Shutter Island": ["thriller", "mystery", "drama"],
    "Black Panther": ["action", "superhero", "fantasy"],
    "Avatar": ["sci-fi", "fantasy", "adventure"]
}

# Step 1: Ask user for preferences
print("Welcome to the Movie Recommender!")
print("What types of movies do you like?")
print("Examples: action, sci-fi, drama, romance, comedy, thriller, superhero, mystery, fantasy, adventure")

user_input = input("\nEnter your favorite genres (comma-separated): ").lower()
user_likes = [genre.strip() for genre in user_input.split(",")]

# Step 2: Compute matching score
def recommend_movies(user_likes):
    scores = {}
    for movie, genres in movies.items():
        score = len(set(genres) & set(user_likes))  # count common genres
        if score > 0:
            scores[movie] = score
    # Sort movies by match score (descending)
    recommended = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return recommended

# Step 3: Get and display recommendations
recommendations = recommend_movies(user_likes)

print("\n Based on your interests, here are some recommendations:\n")

if not recommendations:
    print(" Sorry, no matching movies found. Try different genres.")
else:
    for movie, score in recommendations:
        print(f" {movie}  (match score: {score})")

print("\n Tip: Try adding more genres next time for better recommendations!")d