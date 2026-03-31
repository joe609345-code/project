# Simple Movie Recommendation System

movies = {
    "Action": ["Avengers", "Mad Max", "John Wick"],
    "Comedy": ["The Mask", "Superbad", "Step Brothers"],
    "Drama": ["Forrest Gump", "The Shawshank Redemption", "Fight Club"],
    "Horror": ["The Conjuring", "Insidious", "It"]
}

print("Available Genres:")
for genre in movies:
    print("-", genre)

user_choice = input("\nEnter your favorite genre: ").title()

if user_choice in movies:
    print("\nRecommended Movies:")
    for movie in movies[user_choice]:
        print("-", movie)
else:
    print("Sorry, genre not found!")
