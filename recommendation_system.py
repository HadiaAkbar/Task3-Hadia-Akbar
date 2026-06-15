import math
from collections import Counter


def cosine_similarity(user_vector, item_vector):

    common_words = set(user_vector.keys()) & set(item_vector.keys())

    score = 0
    for word in common_words:
        score += user_vector[word] * item_vector[word]

    user_length = 0
    for value in user_vector.values():
        user_length += value ** 2

    item_length = 0
    for value in item_vector.values():
        item_length += value ** 2

    result = math.sqrt(user_length) * math.sqrt(item_length)

    if result == 0:
        return 0

    return score / result



def recommend_movies(interests, movies):

    user_preferences = Counter(interests)
    results = []

    for movie in movies:

        movie_tags = Counter(movie["tags"])

        match = cosine_similarity(
            user_preferences,
            movie_tags
        )

        results.append({
            "name": movie["title"],
            "info": movie["description"],
            "score": match
        })


    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results



def main():

    print("====================================")
    print(" DecodeLabs AI Recommendation System ")
    print("====================================")

    movies = [
        {
            "title": "The Matrix",
            "description": "A sci-fi movie about virtual reality and technology.",
            "tags": ["sci-fi", "action", "technology"]
        },
        {
            "title": "Inception",
            "description": "A thriller involving dreams and the human mind.",
            "tags": ["sci-fi", "thriller", "mind"]
        },
        {
            "title": "The Godfather",
            "description": "A crime drama about family and power.",
            "tags": ["crime", "drama", "classic"]
        },
        {
            "title": "Interstellar",
            "description": "A space adventure about time and emotions.",
            "tags": ["sci-fi", "space", "emotional"]
        },
        {
            "title": "The Dark Knight",
            "description": "A superhero movie with crime and action.",
            "tags": ["action", "crime", "drama"]
        },
        {
            "title": "Spirited Away",
            "description": "An animated fantasy adventure.",
            "tags": ["animation", "fantasy", "adventure"]
        },
        {
            "title": "Pulp Fiction",
            "description": "A crime movie with unique storytelling.",
            "tags": ["crime", "action", "classic"]
        },
        {
            "title": "The Grand Budapest Hotel",
            "description": "A comedy adventure with a unique style.",
            "tags": ["comedy", "adventure", "fun"]
        }
    ]


    print("\nAvailable tags:")
    print("sci-fi, action, crime, drama, thriller, comedy, fantasy, animation")

    user_input = input(
        "\nEnter your interests separated by commas: "
    )


    interests = []

    for item in user_input.split(","):
        if item.strip():
            interests.append(item.strip().lower())


    if len(interests) == 0:
        print("Please enter some interests.")
        return


    print("\nFinding recommendations...")

    recommendations = recommend_movies(
        interests,
        movies
    )


    print("\nRecommended Movies:")

    found = False

    for movie in recommendations:

        if movie["score"] > 0:

            found = True

            print(
                "\n",
                movie["name"],
                "- Match:",
                round(movie["score"], 2)
            )

            print(movie["info"])


    if not found:
        print(
            "\nNo matching recommendations found."
        )



if __name__ == "__main__":
    main()
