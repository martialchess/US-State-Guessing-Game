# U.S. States Game 🐢🇺🇸

A Python turtle-based interactive game where you guess U.S. states and they appear on the map at their correct location.  
Built with **turtle** for graphics and **pandas** for data handling.

This project contains **two implementations**:

---

## 1. Instructor’s Version
- Uses direct pandas lookups (`data[data.state == answer]`) for each guess.
- Creates a new turtle instance per correct answer.
- Stores states in a list.

### ✅ Pros
- Easy to read and follow for beginners.
- Ties directly into pandas basics (filtering DataFrames).
- No preprocessing overhead.

### ❌ Cons
- List membership checks are O(n).
- Each guess does a mini scan on the DataFrame.
- Repeated creation of turtle instances.

---

## 2. Optimized Version
- Stores states in a **set** for O(1) membership checking.
- Precomputes coordinates into a **dict** for direct lookup.
- Reuses a single hidden writer turtle.

### ✅ Pros
- More efficient (O(1) lookups).
- Cleaner structure (reusable writer turtle).
- Scales better if dataset grows beyond 50 states.

### ❌ Cons
- Slightly more abstract (uses `.set_index().T.to_dict('list')`).
- Less beginner-friendly compared to the instructor’s approach.

---

## How to Run
1. Clone this repo.
2. Run either `main.py` (optimized version) or `instructor.py`.
3. Type state names into the prompt to guess their locations.
4. Type `Exit` to quit and generate a `states_to_learn.csv` file with unguessed states.

---

## Files
- `main.py` → Optimized version
- `instructor.py` → Instructor’s version
- `50_states.csv` → Data with state names and coordinates
- `blank_states_img.gif` → U.S. map outline
- `states_to_learn.csv` → Generated file with missed states

---

## Requirements
- Python 3.x
- pandas
- turtle (standard library)

---
## Install dependencies:
pip install -r requirements.txt

## Run The Game
python main.py        # Optimized version
python instructor.py  # Instructor's version
