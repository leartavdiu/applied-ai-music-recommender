# AI Interactions Log

> **Stretch features only.** Only fill in the sections that apply to stretch features you attempted. If you did not attempt a stretch feature, leave its section blank or delete it. This file is not required for the core project.

---

## Agentic Workflow (SF8)

> Document your experience using an AI agent (e.g., Cursor Agent, Claude, Copilot) to make multi-step changes autonomously.

**What task did you give the agent?**

I asked the AI agent to help add the optional stretch features to my music recommender. The goal was to make the project more advanced by adding new song attributes, adding multiple scoring modes, adding diversity logic, and making the terminal output easier to read.

**Prompts used:**

```text
Can you help me add five advanced song features to my songs.csv file and update recommender.py so the scoring logic uses those new features?
```

```text
Can you help me create multiple scoring modes like genre-first, mood-first, and energy-focused without making the code too complicated?
```

```text
Can you add a diversity penalty so the recommender does not suggest too many songs from the same artist or genre in the top results?
```

```text
Can you help me format the terminal output as a clean table that shows the song title, artist, score, and reasons?
```

**What did the agent generate or change?**

The agent helped update `data/songs.csv` by adding new advanced attributes: popularity, release_decade, lyrical_complexity, instrumentalness, and live_energy.

The agent also helped update `src/recommender.py` by changing the loading logic so the new columns are converted into numbers. It added scoring support for the new features, multiple scoring modes, and a diversity penalty for repeated artists or genres.

The agent helped update `src/main.py` so the recommender can run with different user profiles and display the results in a simple table.

**What did you verify or fix manually?**

I manually checked that every row in `songs.csv` had the same number of columns and that the new values were valid numbers. I also checked that `load_songs()` still loaded the full dataset without errors.

I ran the program with `python -m src.main` to make sure the recommendations printed correctly. I also ran `python -m pytest` to make sure the tests still passed. I reviewed the scoring reasons to make sure they matched the actual scoring logic instead of being generic explanations.

---

## Design Pattern (SF10)

> Document how AI helped you choose or implement a design pattern.

**Which design pattern did you use?**

I used a simple Strategy pattern.

**How did AI help you brainstorm or implement it?**

The AI helped me think of different scoring strategies, like genre-first, mood-first, and energy-focused. Instead of making separate classes for each strategy, the AI suggested using a dictionary of weights for each mode. This kept the code simple while still letting the recommender change behavior depending on the selected mode.

**How does the pattern appear in your final code?**

The pattern appears in `src/recommender.py` through the `get_mode_weights()` function. Each scoring mode has its own set of weights. The `score_song()` function checks the user’s selected mode and then uses those weights to calculate the score.

For example, genre-first gives more weight to genre matches, mood-first gives more weight to mood matches, and energy-focused gives more weight to energy, tempo, danceability, and live energy. This lets the same recommender use different ranking strategies without rewriting the whole scoring function.