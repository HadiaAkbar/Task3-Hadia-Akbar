import json
import math
from collections import Counter

def calculate_cosine_similarity(vec1, vec2):
    """Calculates the cosine similarity between two frequency vectors."""
    intersection = set(vec1.keys()) & set(vec2.keys())
    numerator = sum([vec1[x] * vec2[x] for x in intersection])

    sum1 = sum([vec1[x]**2 for x in vec1.keys()])
    sum2 = sum([vec2[x]**2 for x in vec2.keys()])
    denominator = math.sqrt(sum1) * math.sqrt(sum2)

    if not denominator:
        return 0.0
    else:
        return float(numerator) / denominator

def get_recommendations(user_interests, items):
    """Matches user interests with items using cosine similarity logic."""
    user_vector = Counter(user_interests)
    recommendations = []

    for item in items:
        item_vector = Counter(item['tags'])
        similarity = calculate_cosine_similarity(user_vector, item_vector)
        recommendations.append({
            'title': item['title'],
            'description': item['description'],
            'similarity': similarity
        })

    # Sort items by similarity score in descending order
    recommendations.sort(key=lambda x: x['similarity'], reverse=True)
    return recommendations

def main():
    # Sample Dataset: Movies with tags/genres
    movies_dataset = [
        {"title": "The Matrix", "description": "A sci-fi action classic about simulated reality.", "tags": ["sci-fi", "action", "cyberpunk", "philosophical"]},
        {"title": "Inception", "description": "A mind-bending thriller about dream infiltration.", "tags": ["sci-fi", "thriller", "heist", "complex"]},
        {"title": "The Godfather", "description": "A masterpiece of crime drama and family loyalty.", "tags": ["crime", "drama", "classic", "mafia"]},
        {"title": "Pulp Fiction", "description": "Interweaving stories of crime and dark humor.", "tags": ["crime", "dark humor", "cult classic", "action"]},
        {"title": "Interstellar", "description": "A space epic exploring love and time dilation.", "tags": ["sci-fi", "space", "emotional", "scientific"]},
        {"title": "The Dark Knight", "description": "A gritty superhero drama featuring the Joker.", "tags": ["action", "crime", "drama", "superhero"]},
        {"title": "Spirited Away", "description": "A magical journey through a spirit realm.", "tags": ["animation", "fantasy", "adventure", "japanese"]},
        {"title": "The Grand Budapest Hotel", "description": "A whimsical comedy about a legendary concierge.", "tags": ["comedy", "adventure", "quirky", "visual"]},
    ]

    print("--- Welcome to DecodeLabs AI Recommendation Engine ---")
    print("Available Genres/Tags: sci-fi, action, crime, drama, thriller, comedy, fantasy, animation, etc.")
    
    user_input = input("\nEnter your interests (comma-separated, e.g., 'sci-fi, space, action'): ")
    user_interests = [tag.strip().lower() for tag in user_input.split(',') if tag.strip()]

    if not user_interests:
        print("No interests provided. Please try again.")
        return

    print(f"\nAnalyzing your preferences for: {', '.join(user_interests)}...")
    
    recommendations = get_recommendations(user_interests, movies_dataset)

    print("\n--- Recommended for You ---")
    count = 0
    for rec in recommendations:
        if rec['similarity'] > 0:
            count += 1
            print(f"{count}. {rec['title']} (Match Score: {rec['similarity']:.2f})")
            print(f"   {rec['description']}\n")
    
    if count == 0:
        print("Sorry, we couldn't find any close matches for your interests.")

if __name__ == "__main__":
    main()
