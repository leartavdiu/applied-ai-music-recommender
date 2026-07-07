"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.
"""

from src.recommender import load_songs, recommend_songs


def shorten(text: str, max_length: int = 70) -> str:
    """Shorten long text so the terminal table stays readable."""
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def print_recommendation_table(recommendations) -> None:
    """Print recommendations in a simple ASCII table."""
    print("+----+----------------------+----------------+-------+------------------------------+")
    print("| #  | Song                 | Artist         | Score | Reasons                      |")
    print("+----+----------------------+----------------+-------+------------------------------+")

    for index, rec in enumerate(recommendations, start=1):
        song, score, explanation = rec
        title = shorten(song["title"], 20)
        artist = shorten(song["artist"], 14)
        reasons = shorten(explanation, 28)

        print(f"| {index:<2} | {title:<20} | {artist:<14} | {score:<5.2f} | {reasons:<28} |")

    print("+----+----------------------+----------------+-------+------------------------------+")


def main() -> None:
    songs = load_songs("data/songs.csv")

    profiles = {
        "High-Energy Pop": {
            "genre": "pop",
            "mood": "happy",
            "energy": 0.8,
            "tempo_bpm": 120,
            "valence": 0.8,
            "danceability": 0.8,
            "acousticness": 0.2,
            "popularity": 80,
            "release_decade": 2020,
            "lyrical_complexity": 0.4,
            "instrumentalness": 0.05,
            "live_energy": 0.7,
            "mode": "genre-first",
        },
        "Chill Lofi": {
            "genre": "lofi",
            "mood": "chill",
            "energy": 0.4,
            "tempo_bpm": 80,
            "valence": 0.6,
            "danceability": 0.6,
            "acousticness": 0.8,
            "popularity": 60,
            "release_decade": 2020,
            "lyrical_complexity": 0.2,
            "instrumentalness": 0.7,
            "live_energy": 0.2,
            "mode": "mood-first",
        },
        "Deep Intense Rock": {
            "genre": "rock",
            "mood": "intense",
            "energy": 0.9,
            "tempo_bpm": 145,
            "valence": 0.4,
            "danceability": 0.6,
            "acousticness": 0.1,
            "popularity": 70,
            "release_decade": 2010,
            "lyrical_complexity": 0.6,
            "instrumentalness": 0.1,
            "live_energy": 0.8,
            "mode": "energy-focused",
        },
    }

    for profile_name, user_prefs in profiles.items():
        print(f"\n=== {profile_name} ===")
        print(f"Scoring mode: {user_prefs['mode']}")
        print(f"User profile: {user_prefs}\n")

        recommendations = recommend_songs(user_prefs, songs, k=5)
        print_recommendation_table(recommendations)


if __name__ == "__main__":
    main()