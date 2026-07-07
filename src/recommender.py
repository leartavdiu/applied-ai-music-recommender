from typing import List, Dict, Tuple
from dataclasses import dataclass
import csv


@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float


@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool


class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        """Return the top k songs for a user profile."""
        ranked_songs = sorted(
            self.songs,
            key=lambda song: self._score_song_object(user, song),
            reverse=True
        )
        return ranked_songs[:k]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        """Explain why a song was recommended."""
        reasons = []

        if song.genre.lower() == user.favorite_genre.lower():
            reasons.append("genre match")

        if song.mood.lower() == user.favorite_mood.lower():
            reasons.append("mood match")

        energy_difference = abs(song.energy - user.target_energy)
        reasons.append(f"energy is close by {energy_difference:.2f}")

        if user.likes_acoustic and song.acousticness >= 0.6:
            reasons.append("matches acoustic preference")

        if not reasons:
            return "This song was recommended based on its overall score."

        return ", ".join(reasons)

    def _score_song_object(self, user: UserProfile, song: Song) -> float:
        """Score a Song object against a UserProfile object."""
        score = 0.0

        if song.genre.lower() == user.favorite_genre.lower():
            score += 2.0

        if song.mood.lower() == user.favorite_mood.lower():
            score += 1.0

        score += max(0, 1 - abs(song.energy - user.target_energy))

        if user.likes_acoustic:
            score += song.acousticness
        else:
            score += 1 - song.acousticness

        return score


def load_songs(csv_path: str) -> List[Dict]:
    """
    Loads songs from a CSV file.
    Required by src/main.py
    """
    songs = []

    with open(csv_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            song = {
                "id": int(row["id"]),
                "title": row["title"],
                "artist": row["artist"],
                "genre": row["genre"],
                "mood": row["mood"],
                "energy": float(row["energy"]),
                "tempo_bpm": float(row["tempo_bpm"]),
                "valence": float(row["valence"]),
                "danceability": float(row["danceability"]),
                "acousticness": float(row["acousticness"]),
            }
            songs.append(song)

    return songs


def closeness_score(song_value: float, target_value: float, max_difference: float = 1.0) -> float:
    """Calculate points based on how close a song value is to the target value."""
    difference = abs(song_value - target_value)
    score = 1 - (difference / max_difference)
    return max(0, score)


def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """
    Scores a single song against user preferences.
    Required by recommend_songs() and src/main.py
    """
    score = 0.0
    reasons = []

    if song["genre"].lower() == user_prefs["genre"].lower():
        score += 2.0
        reasons.append("genre match (+2.0)")

    if song["mood"].lower() == user_prefs["mood"].lower():
        score += 1.0
        reasons.append("mood match (+1.0)")

    energy_points = closeness_score(song["energy"], user_prefs["energy"])
    score += energy_points
    reasons.append(f"energy closeness (+{energy_points:.2f})")

    if "tempo_bpm" in user_prefs:
        tempo_points = closeness_score(
            song["tempo_bpm"],
            user_prefs["tempo_bpm"],
            max_difference=100
        )
        score += tempo_points
        reasons.append(f"tempo closeness (+{tempo_points:.2f})")

    if "valence" in user_prefs:
        valence_points = closeness_score(song["valence"], user_prefs["valence"]) * 0.5
        score += valence_points
        reasons.append(f"valence closeness (+{valence_points:.2f})")

    if "danceability" in user_prefs:
        danceability_points = closeness_score(
            song["danceability"],
            user_prefs["danceability"]
        ) * 0.5
        score += danceability_points
        reasons.append(f"danceability closeness (+{danceability_points:.2f})")

    if "acousticness" in user_prefs:
        acousticness_points = closeness_score(
            song["acousticness"],
            user_prefs["acousticness"]
        ) * 0.5
        score += acousticness_points
        reasons.append(f"acousticness closeness (+{acousticness_points:.2f})")

    return round(score, 2), reasons


def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """
    Functional implementation of the recommendation logic.
    Required by src/main.py
    """
    scored_songs = []

    for song in songs:
        score, reasons = score_song(user_prefs, song)
        explanation = "; ".join(reasons)
        scored_songs.append((song, score, explanation))

    ranked_songs = sorted(
        scored_songs,
        key=lambda rec: rec[1],
        reverse=True
    )

    return ranked_songs[:k]