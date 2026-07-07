# 🎵 Music Recommender Simulation

## Project Summary

My version of this project is a simple music recommender that suggests songs based on a user’s taste profile. The system looks at features like genre, mood, energy, and tempo to decide which songs are the best match. It gives each song a score based on how close it is to what the user likes, then recommends the highest-scoring songs.

---

## How The System Works

My recommender uses a content-based approach. This means it recommends songs by comparing the features of each song to the user’s taste profile. Each Song uses id, title, artist, genre, mood, energy, tempo_bpm, valence, danceability, and acousticness. The user preferences store the user’s favorite genre, favorite mood, target energy, and optional targets like tempo, valence, danceability, and acousticness.

The recommender gives each song a score based on how close it is to the user profile. Genre and mood matches are important because they usually define the overall vibe of a song. Numerical features like energy, tempo, valence, danceability, and acousticness are scored by closeness. This means the system rewards songs that are close to what the user likes instead of just picking songs with the highest numbers.

My sample user profile is:

```text
favorite_genre: lofi
favorite_mood: chill
target_energy: 0.40
target_tempo_bpm: 80
target_valence: 0.60
target_danceability: 0.60
target_acousticness: 0.80
```

Algorithm Recipe:

1. Load all songs from the CSV file.
2. Create a user profile with the listener’s preferences.
3. Check every song in the catalog one at a time.
4. Start each song with a score of 0.
5. Add 2.0 points if the song’s genre matches the user’s favorite genre.
6. Add 1.0 point if the song’s mood matches the user’s favorite mood.
7. Add points based on how close the song’s energy is to the user’s target energy.
8. Add points based on how close the song’s tempo is to the user’s target tempo.
9. Add smaller closeness points for valence, danceability, and acousticness.
10. Sort all songs from highest score to lowest score.
11. Recommend the top songs.

Data flow:

```text
User Preferences → Score Each Song → Sort Songs by Score → Recommend Top Songs
```

One limitation is that this system may over-prioritize genre. A song from a different genre could still match the user’s mood, energy, and tempo, but it might rank lower because the genre does not match. Another limitation is that the catalog is small, so some genres or moods may not be represented enough. This can make the recommendations less fair or less accurate for users with different music tastes.

---

## Getting Started

### Setup

1. Create a virtual environment optional but recommended:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:

   ```bash
   python -m src.main
   ```

### Running Tests

Run the starter tests with:

```bash
python -m pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Here is a sample of my recommender’s output for multiple user profiles:

### High-Energy Pop

```text
User profile: {'genre': 'pop', 'mood': 'happy', 'energy': 0.8}

Top recommendations:

Sunrise City - Score: 3.98
Because: genre match (+2.0); mood match (+1.0); energy closeness (+0.98)

Afterparty Lights - Score: 2.91
Because: genre match (+2.0); energy closeness (+0.91)

Gym Hero - Score: 2.87
Because: genre match (+2.0); energy closeness (+0.87)

Rooftop Lights - Score: 1.96
Because: mood match (+1.0); energy closeness (+0.96)

Neon Streets - Score: 0.97
Because: energy closeness (+0.97)
```

### Chill Lofi

```text
User profile: {'genre': 'lofi', 'mood': 'chill', 'energy': 0.4}

Top recommendations:

Midnight Coding - Score: 3.98
Because: genre match (+2.0); mood match (+1.0); energy closeness (+0.98)

Library Rain - Score: 3.95
Because: genre match (+2.0); mood match (+1.0); energy closeness (+0.95)

Focus Flow - Score: 3.00
Because: genre match (+2.0); energy closeness (+1.00)

Study Break - Score: 2.96
Because: genre match (+2.0); energy closeness (+0.96)

Spacewalk Thoughts - Score: 1.88
Because: mood match (+1.0); energy closeness (+0.88)
```

### Deep Intense Rock

```text
User profile: {'genre': 'rock', 'mood': 'intense', 'energy': 0.9}

Top recommendations:

Storm Runner - Score: 3.99
Because: genre match (+2.0); mood match (+1.0); energy closeness (+0.99)

Heavy Hearts - Score: 2.80
Because: genre match (+2.0); energy closeness (+0.80)

Gym Hero - Score: 1.97
Because: mood match (+1.0); energy closeness (+0.97)

Neon Streets - Score: 1.93
Because: mood match (+1.0); energy closeness (+0.93)

Afterparty Lights - Score: 0.99
Because: energy closeness (+0.99)
```

### Edge Case Sad High Energy

```text
User profile: {'genre': 'pop', 'mood': 'sad', 'energy': 0.9}

Top recommendations:

Afterparty Lights - Score: 2.99
Because: genre match (+2.0); energy closeness (+0.99)

Gym Hero - Score: 2.97
Because: genre match (+2.0); energy closeness (+0.97)

Sunrise City - Score: 2.92
Because: genre match (+2.0); energy closeness (+0.92)

Heavy Hearts - Score: 1.80
Because: mood match (+1.0); energy closeness (+0.80)

Storm Runner - Score: 0.99
Because: energy closeness (+0.99)
```


After adding the stretch features, the terminal also displays recommendations in a formatted table with columns for rank, song, artist, score, and reasons.
**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

I tested the recommender with different user profiles to see if the results changed in a way that made sense. The High-Energy Pop profile recommended songs like Sunrise City and Gym Hero because they matched pop, happy, or high energy. The Deep Intense Rock profile ranked Storm Runner first because it matched rock, intense mood, and high energy.

I also tested an edge case profile with sad mood but high energy. Gym Hero ranked first even though it is not a sad song. It ranked high because it matched pop and had energy close to 0.9. This shows that the system can be correct mathematically but still not fully match the emotional vibe a user wants.

For my small experiment, I temporarily removed mood from the score. Without mood, the system relied more on genre and energy. The results were still ranked, but they felt less accurate for the actual vibe of the song, so I decided mood should stay in the scoring rule.

---

## Limitations and Risks

This recommender has some clear limitations. It only uses a small song catalog, so it cannot represent every type of music or every kind of listener. It also does not understand lyrics, artist meaning, language, culture, or why a song feels emotional to a person.

Another limitation is that the system can over-prioritize genre and energy. For example, Gym Hero ranked high for the sad high-energy profile because it matched pop and high energy, even though it did not match the sad mood. This shows that the recommender can produce results that make sense by score but do not always feel perfect to a real listener.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

This project helped me understand how recommender systems turn data into predictions. The system does not actually “know” what music someone likes. It uses features like genre, mood, and energy to calculate a score, then ranks the songs based on that score.

I also learned that bias or unfairness can show up when the dataset is small or when the scoring weights are too strong. If one genre or mood appears more often, the system may recommend it more. If genre is weighted too heavily, the system might ignore songs that have the right mood or energy but belong to a different genre.