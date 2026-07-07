# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name  

**VibeFinder 1.0**

---

## 2. Intended Use  

This recommender is designed to suggest songs based on a user’s music taste profile. It generates recommendations by looking at features like genre, mood, and energy. It assumes the user has a few clear preferences, such as liking pop, chill music, or high-energy songs.

This is not meant to be a real recommender for real users. It is a classroom simulation to help explain how recommendation systems work.

---

## 3. How the Model Works  

The model uses a simple content-based scoring system. This means it looks at the features of each song and compares them to the user’s preferences. Each song has features like genre, mood, energy, tempo, valence, danceability, and acousticness.

The recommender gives points when a song matches the user’s genre or mood. It also gives points when the song’s energy is close to the user’s target energy. After every song gets a score, the system sorts the songs from highest score to lowest score and recommends the top results.

The main change from the starter logic is that the recommender no longer just returns the first few songs. It now calculates a score for every song and gives reasons for each recommendation, like “genre match” or “energy closeness.”

---

## 4. Data  

The model uses a CSV song catalog with 20 songs. The starter file originally had 10 songs, and I added more songs to make the catalog more diverse. The dataset includes genres like pop, lofi, rock, ambient, jazz, synthwave, indie, EDM, soul, hip-hop, and folk.

The dataset includes features like title, artist, genre, mood, energy, tempo_bpm, valence, danceability, and acousticness. Even though these features help describe a song, the dataset is still small. It does not include lyrics, language, user listening history, skips, replays, or playlist behavior. I added popularity, release_decade, lyrical_complexity, instrumentalness, and live_energy as stretch features to make the scoring more detailed.

---

## 5. Strengths  

The system works well when the user has clear preferences. For example, if the user wants happy pop music, the recommender correctly ranks songs like Sunrise City and Gym Hero near the top. If the user wants intense rock, Storm Runner ranks first because it matches rock, intense mood, and high energy.

The scoring is also easy to understand because the system explains why each song was recommended. This makes the recommender more transparent than just showing a list of songs with no explanation.

---

## 6. Limitations and Bias 

One weakness I found is that the system can over-prioritize genre and energy. For example, in the sad high-energy profile, Gym Hero ranked high because it matched pop and high energy, even though it did not match the sad mood. This shows that the recommender can produce results that make sense mathematically but do not always match the emotional feeling the user wants.

The catalog is also small, so some genres and moods have fewer options than others. This can make the system repeat similar songs across different profiles. It also does not understand lyrics, language, culture, or personal memories connected to music, which are all important parts of real music taste.

I also added a diversity penalty to reduce filter bubbles. If a song has the same artist or genre as something already selected in the top recommendations, its score is slightly lowered. This helps the recommender avoid giving too many similar results in a row and gives other artists or genres a better chance to appear.

---

## 7. Evaluation  

I tested the recommender with multiple user profiles, including High-Energy Pop, Chill Lofi, Deep Intense Rock, and an edge case profile with sad mood but high energy. The High-Energy Pop profile mostly recommended songs like Sunrise City and Gym Hero because they matched pop, happy, or high energy. The Chill Lofi profile shifted toward lower-energy songs like Midnight Coding, Library Rain, and Focus Flow because those songs matched the lofi style and calmer energy.

The Deep Intense Rock profile worked well because Storm Runner ranked first. That made sense because it matched rock, intense mood, and high energy. Compared to Chill Lofi, the Deep Intense Rock profile gave much more intense and energetic results, which shows the recommender is reacting to the user profile.

The edge case profile was the most surprising. Gym Hero ranked first for a sad high-energy profile even though it is not actually sad. This happened because it matched pop and had energy close to 0.9. That showed me that the system can be mathematically correct but still not fully match the user’s emotional vibe.

I also tried a small experiment where I temporarily removed mood from the score. The rankings depended more on genre and energy, but the recommendations felt less accurate for the actual vibe of the song. Because of that, I think mood should stay in the scoring rule.

---

## 8. Future Work  

In the future, I would improve the model by adding more songs and more user preferences. It would be helpful to include features like favorite artists, skipped songs, replay history, playlists, lyrics, and language. These would make the recommender feel more realistic.

I would also improve the explanations so the user can understand why each song was picked. Another improvement would be adding more variety to the top results, so the system does not recommend songs that are too similar every time.

---

## 9. Personal Reflection  

This project helped me understand how recommender systems turn data into scores and rankings. The system does not actually understand music the way a person does. It just compares features and gives points based on matches.

I also learned that small scoring choices can change the recommendations a lot. If genre or energy is weighted too heavily, the system might ignore songs that match the user’s mood better. This made me see why real recommendation apps need more data and better ways to explain their results.