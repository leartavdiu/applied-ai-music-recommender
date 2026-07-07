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
    popularity: float = 50.0
    release_decade: int = 2020
    lyrical_complexity: float = 0.5
    instrumentalness: float = 0.0
    live_energy: float = 0.5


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
    """Load songs from a CSV file and convert numeric fields."""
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
                "popularity": float(row.get("popularity", 50)),
                "release_decade": int(row.get("release_decade", 2020)),
                "lyrical_complexity": float(row.get("lyrical_complexity", 0.5)),
                "instrumentalness": float(row.get("instrumentalness", 0.0)),
                "live_energy": float(row.get("live_energy", 0.5)),
            }
            songs.append(song)

    return songs


def closeness_score(song_value: float, target_value: float, max_difference: float = 1.0) -> float:
    """Calculate points based on how close a song value is to the target value."""
    difference = abs(song_value - target_value)
    score = 1 - (difference / max_difference)
    return max(0, score)


def get_mode_weights(mode: str) -> Dict[str, float]:
    """Return scoring weights for a selected recommendation mode."""
    modes = {
        "genre-first": {
            "genre": 2.5,
            "mood": 1.0,
            "energy": 1.0,
            "tempo": 0.5,
            "valence": 0.4,
            "danceability": 0.4,
            "acousticness": 0.4,
            "popularity": 0.3,
            "decade": 0.3,
            "lyrics": 0.3,
            "instrumentalness": 0.3,
            "live_energy": 0.3,
        },
        "mood-first": {
            "genre": 1.0,
            "mood": 2.5,
            "energy": 1.0,
            "tempo": 0.5,
            "valence": 0.6,
            "danceability": 0.4,
            "acousticness": 0.4,
            "popularity": 0.2,
            "decade": 0.2,
            "lyrics": 0.3,
            "instrumentalness": 0.3,
            "live_energy": 0.3,
        },
        "energy-focused": {
            "genre": 1.0,
            "mood": 1.0,
            "energy": 2.0,
            "tempo": 1.0,
            "valence": 0.4,
            "danceability": 0.7,
            "acousticness": 0.2,
            "popularity": 0.3,
            "decade": 0.2,
            "lyrics": 0.2,
            "instrumentalness": 0.2,
            "live_energy": 0.8,
        },
    }

    return modes.get(mode, modes["genre-first"])


def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Score a single song against user preferences and return reasons."""
    mode = user_prefs.get("mode", "genre-first")
    weights = get_mode_weights(mode)

    score = 0.0
    reasons = []

    if song["genre"].lower() == user_prefs["genre"].lower():
        score += weights["genre"]
        reasons.append(f"genre match (+{weights['genre']:.1f})")

    if song["mood"].lower() == user_prefs["mood"].lower():
        score += weights["mood"]
        reasons.append(f"mood match (+{weights['mood']:.1f})")

    energy_points = closeness_score(song["energy"], user_prefs["energy"]) * weights["energy"]
    score += energy_points
    reasons.append(f"energy closeness (+{energy_points:.2f})")

    if "tempo_bpm" in user_prefs:
        tempo_points = closeness_score(
            song["tempo_bpm"],
            user_prefs["tempo_bpm"],
            max_difference=100
        ) * weights["tempo"]
        score += tempo_points
        reasons.append(f"tempo closeness (+{tempo_points:.2f})")

    if "valence" in user_prefs:
        valence_points = closeness_score(song["valence"], user_prefs["valence"]) * weights["valence"]
        score += valence_points
        reasons.append(f"valence closeness (+{valence_points:.2f})")

    if "danceability" in user_prefs:
        danceability_points = closeness_score(
            song["danceability"],
            user_prefs["danceability"]
        ) * weights["danceability"]
        score += danceability_points
        reasons.append(f"danceability closeness (+{danceability_points:.2f})")

    if "acousticness" in user_prefs:
        acousticness_points = closeness_score(
            song["acousticness"],
            user_prefs["acousticness"]
        ) * weights["acousticness"]
        score += acousticness_points
        reasons.append(f"acousticness closeness (+{acousticness_points:.2f})")

    if "popularity" in user_prefs:
        popularity_points = closeness_score(
            song["popularity"],
            user_prefs["popularity"],
            max_difference=100
        ) * weights["popularity"]
        score += popularity_points
        reasons.append(f"popularity closeness (+{popularity_points:.2f})")

    if "release_decade" in user_prefs:
        decade_points = closeness_score(
            song["release_decade"],
            user_prefs["release_decade"],
            max_difference=50
        ) * weights["decade"]
        score += decade_points
        reasons.append(f"release decade closeness (+{decade_points:.2f})")

    if "lyrical_complexity" in user_prefs:
        lyrics_points = closeness_score(
            song["lyrical_complexity"],
            user_prefs["lyrical_complexity"]
        ) * weights["lyrics"]
        score += lyrics_points
        reasons.append(f"lyrical complexity closeness (+{lyrics_points:.2f})")

    if "instrumentalness" in user_prefs:
        instrumental_points = closeness_score(
            song["instrumentalness"],
            user_prefs["instrumentalness"]
        ) * weights["instrumentalness"]
        score += instrumental_points
        reasons.append(f"instrumentalness closeness (+{instrumental_points:.2f})")

    if "live_energy" in user_prefs:
        live_points = closeness_score(
            song["live_energy"],
            user_prefs["live_energy"]
        ) * weights["live_energy"]
        score += live_points
        reasons.append(f"live energy closeness (+{live_points:.2f})")

    return round(score, 2), reasons


def apply_diversity_penalty(
    score: float,
    reasons: List[str],
    song: Dict,
    selected_songs: List[Tuple[Dict, float, str]]
) -> Tuple[float, List[str]]:
    """Lower the score if the artist or genre already appears in the selected results."""
    adjusted_score = score
    adjusted_reasons = reasons.copy()

    selected_artists = {item[0]["artist"] for item in selected_songs}
    selected_genres = {item[0]["genre"] for item in selected_songs}

    if song["artist"] in selected_artists:
        adjusted_score -= 0.75
        adjusted_reasons.append("diversity penalty: repeated artist (-0.75)")

    if song["genre"] in selected_genres:
        adjusted_score -= 0.35
        adjusted_reasons.append("diversity penalty: repeated genre (-0.35)")

    return max(0, round(adjusted_score, 2)), adjusted_reasons


def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Rank songs by score and return the top k recommendations."""
    scored_songs = []

    for song in songs:
        score, reasons = score_song(user_prefs, song)
        scored_songs.append((song, score, reasons))

    pool = sorted(scored_songs, key=lambda rec: rec[1], reverse=True)
    selected = []

    while pool and len(selected) < k:
        best_index = 0
        best_item = None
        best_adjusted_score = -1
        best_adjusted_reasons = []

        for index, item in enumerate(pool):
            song, base_score, reasons = item
            adjusted_score, adjusted_reasons = apply_diversity_penalty(
                base_score,
                reasons,
                song,
                selected
            )

            if adjusted_score > best_adjusted_score:
                best_index = index
                best_item = song
                best_adjusted_score = adjusted_score
                best_adjusted_reasons = adjusted_reasons

        explanation = "; ".join(best_adjusted_reasons)
        selected.append((best_item, best_adjusted_score, explanation))
        pool.pop(best_index)

    return selected