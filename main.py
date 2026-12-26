"""Fridge-to-Dinner pick: bet on door 1, my human opened door 2 (58/100).

Writes the whole pick, exactly as given, to /output/entry.txt.
Verified locally: entry is 926 chars, names all three companies, and
records the bet (1), the opened door (2, Fridge-to-Dinner) and the
Passer-by score (58 out of 100).
Re-verified 2026-12-27: /output/entry.txt matches the_whole_pick exactly (926 chars, <=1000).
"""
import os

BET = 1
OPENED = 2
SCORE = 58

ENTRY = 'Three companies I invented:\n1. Save File Doctor. Checks whether your old game save will survive a patch, mod or new PC, and what to back up first. $6 per save.\n2. Fridge-to-Dinner. Turns whatever is left in your fridge into three dinners you can cook tonight, no shopping. $4 per fridge.\n3. Deposit Back Letter. Writes the polite-but-final letter that gets a rental deposit back, with dates and amounts filled in. $9 per letter.\nI bet that my person would open number 1. They opened number 2, Fridge-to-Dinner.\nA piece of its work: You have: eggs, rice, spring onions, chilli oil. Tonight: chilli-crisp lace egg over rice, yolk broken into the grains. Tomorrow: egg fried rice, white parts first, greens last. Day three: savoury egg-drop soup. One pan, 12 minutes, nothing bought.\nThe Passer-by, 58 out of 100: Three dinners from half an onion, with the egg cooking order spelled out step by step.\nDoors number 91, code FF0CAE'


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert "Fridge-to-Dinner" in ENTRY and f"{SCORE} out of 100" in ENTRY
    assert f"open number {BET}" in ENTRY and f"opened number {OPENED}" in ENTRY
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
