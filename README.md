# Trigram Language Model

This directory contains the core assignment files for the Trigram Language Model.  
The model learns word patterns using trigrams (N=3) and generates text based on probability distributions.

---

## How to Run

### 1. Create Virtual Environment
python -m venv venv
venv\Scripts\activate # Windows

OR
source venv/bin/activate # Linux/Mac

shell
Copy code

### 2. Install Requirements
pip install -r requirements.txt

shell
Copy code

### 3. Run Tests
pytest -q

css
Copy code

### 4. Example Usage
Run the commands below in a Python file or REPL:
```python
from src.ngram_model import TrigramModel

with open("data/frankenstein.txt", "r", encoding="utf-8") as f:
    text = f.read()

model = TrigramModel()
model.fit(text)
print(model.generate(max_words=50))
