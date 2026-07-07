# 🎵 Music Recommender Simulation

## Project Summary

My version of this project is a simple music recommender that suggests songs based on a user’s taste profile. The system looks at features like genre, mood, energy, and tempo to decide which songs are the best match. It gives each song a score based on how close it is to what the user likes, then recommends the highest-scoring songs.

---

## How The System Works

Explain your design in plain language.

Some prompts to answer:

- What features does each `Song` use in your system
  - For example: genre, mood, energy, tempo
- What information does your `UserProfile` store
- How does your `Recommender` compute a score for each song
- How do you choose which songs to recommend

You can include a simple diagram or bullet list if helpful.

My recommender uses a content-based approach. This means it recommends songs by comparing the features of each song to the user’s taste profile. Each Song uses id, title, artist, genre, mood, energy, tempo_bpm, valence, danceability, and acousticness. The UserProfile stores the user’s favorite genre, favorite mood, target energy, target tempo, target valence, target danceability, and target acousticness.

The recommender gives each song a score based on how close it is to the user profile. Genre and mood matches are important because they usually define the overall vibe of a song. Numerical features like energy, tempo, valence, danceability, and acousticness are scored by closeness. This means the system rewards songs that are close to what the user likes instead of just picking songs with the highest numbers.

My sample user profile is:

favorite_genre: lofi
favorite_mood: chill
target_energy: 0.40
target_tempo_bpm: 80
target_valence: 0.60
target_danceability: 0.60
target_acousticness: 0.80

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

User Preferences → Score Each Song → Sort Songs by Score → Recommend Top Songs

One limitation is that this system may over-prioritize genre. A song from a different genre could still match the user’s mood, energy, and tempo, but it might rank lower because the genre does not match. Another limitation is that the catalog is small, so some genres or moods may not be represented enough. This can make the recommendations less fair or less accurate for users with different music tastes.


---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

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
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Paste a sample of your recommender's output here as a text block so a reader can see what it produces:

Top recommendations:

Sunrise City - Score: 3.98
Because: genre match (+2.0); mood match (+1.0); energy closeness (+0.98)

Gym Hero - Score: 2.87
Because: genre match (+2.0); energy closeness (+0.87)

Rooftop Lights - Score: 1.96
Because: mood match (+1.0); energy closeness (+0.96)

Night Drive Loop - Score: 0.95
Because: energy closeness (+0.95)

Storm Runner - Score: 0.89
Because: energy closeness (+0.89)

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this



