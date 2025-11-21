# Trigram Language Model – Design Summary

This file summarizes the key design decisions made while building the trigram language model for the ML internship assignment.

---

## 🧱 Storing N-Gram Counts

The model uses a nested dictionary structure based on:

```python
defaultdict(Counter)
Each key is a tuple (w1, w2) representing two consecutive words, and the value is a Counter object storing possible third words with their frequencies.

Example internal storage:

arduino
Copy code
("the", "creature") → {"was": 3, "ran": 1}
✔ Why this design?
defaultdict avoids key errors and keeps code clean.

Counter automatically manages frequency counts.

Provides efficient lookup for probability calculation.

🧹 Text Cleaning, Padding & Unknown Words
🔧 Cleaning Strategy
Convert text to lowercase.

Remove punctuation using regex: [^A-Za-z0-9\s]

Split on whitespace.

💡 Why this design?
Ensures consistency for word comparison.

Keeps the implementation simple and test-friendly.

Avoids over-complication since the assignment focuses on base modeling.

❗ Padding & Unknown Words
Special tokens like <s> or <unk> are not used intentionally.

Unknown words naturally do not occur because the model learns from the text itself.

Extra tokens would add complexity without improving assignment performance.

🎲 Generating Text & Probabilistic Sampling
🔄 Sampling Process
Select a starting pair (w1, w2) based on trigram frequency.

Predict the next word using weighted sampling:

python
Copy code
random.choices(next_words, weights=weights)[0]
Update (w1, w2) iteratively to continue text generation.

🎯 Why weighted sampling?
Creates more natural variation compared to greedy generation.

Reflects real probability distributions found during training.

⛔ Stopping Conditions
If no continuation exists for a trigram key, generation ends early.

If the input text has fewer than 3 words, no trigram is created.

Matches test expectations regarding empty or short text.

🛡 Edge Case Decisions
Scenario	Model Behavior	Reason
Empty input	Returns ""	Matches expected test output
Less than 3 words	Avoids trigram creation	Prevents errors
No valid next word	Stops generation	Avoids invalid sampling

📌 Outcome
The design preserves clarity, probabilistic accuracy, and test reliability.

The model generates coherent text samples based on trigram statistics.

All provided test cases pass successfully