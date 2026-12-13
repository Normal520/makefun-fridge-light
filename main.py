#!/usr/bin/env python3
"""
Your Fridge Light Saw Everything at 3 A.M. — creative notes (v1)

The judge picks the funnier line head-to-head, so every candidate must
do four jobs in <=160 characters: name a specific leftover, invent an
excuse on the spot, name who gets blamed at breakfast, and land a
twist in the final beat. Deadpan night-shift voice: the light reports,
it does not moralize.

Why the v1 winner wins: tiramisu is specific and stealable, "spoilage
check" is a real 3 a.m. excuse, Dad is a plausible breakfast scapegoat,
and the closing beat turns the light from appliance into witness.

Why the others lose:
- Meatloaf / lasagna lines: good leftovers, but the excuse or the
  blame target is generic, so the last beat has nothing to twist.
- Pickle / cheese lines: vivid, but nobody gets blamed convincingly,
  so they read as snacking, not a cover-up.
- The soup line: strong image, weak punchline — it ends on the act
  instead of on the lie collapsing.
- The cake line: funny blame, but the leftover is too vague
  ("birthday cake" could be anyone's, any night).

v2 revision: the v1 winner ended on "I saw the whole thing", which is
exactly the generic fridge-light line this contest punishes. The
closing beat now belongs to the light itself — "I lit the whole
confession" — so the narrator is implicated in the crime scene, not
just reporting it. "planned to blame" tightened to "will blame" to
buy the characters back. Twist weight raised (2.5 -> 3.5) because in
head-to-head judging the last five words are what a voter remembers;
a tenth candidate (cold pizza, blame-the-neighbor) was added and
still loses: the neighbor is too distant a scapegoat for breakfast.
"""

import os
import stat

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"

# Each candidate: (line, scores) where scores map the judging criteria
# to 0-10: leftover specificity, excuse, blame target, closing twist,
# overall funny.
CANDIDATES = [
    (
        "3:04 a.m.: you ate your sister's last tiramisu slice standing "
        "up, called it a spoilage check, and will blame Dad at "
        "breakfast. I lit the whole confession.",
        {"leftover": 10, "excuse": 9, "blame": 9, "twist": 10, "funny": 10},
    ),
    (
        "You ate the cold meatloaf with your hands, whispered that "
        "protein prevents bad dreams, and will blame your brother at "
        "breakfast. He was asleep. I was not.",
        {"leftover": 8, "excuse": 8, "blame": 8, "twist": 8, "funny": 8},
    ),
    (
        "At 3 a.m. you finished Mom's lasagna corner, called it "
        "structural inspection, and rehearsed blaming the cat at "
        "breakfast. The cat has an alibi: me.",
        {"leftover": 9, "excuse": 9, "blame": 6, "twist": 8, "funny": 8},
    ),
    (
        "You drank pickle brine straight from the jar, said it was "
        "electrolytes, and will blame your roommate at breakfast. "
        "Bold, for a man in her bathrobe.",
        {"leftover": 8, "excuse": 7, "blame": 7, "twist": 9, "funny": 8},
    ),
    (
        "3 a.m.: the last dumplings vanished, you claimed they were "
        "expiring, and Grandma gets blamed at breakfast. She made "
        "them. She counted them.",
        {"leftover": 9, "excuse": 6, "blame": 9, "twist": 8, "funny": 8},
    ),
    (
        "You ate shredded cheese by the handful, called it a "
        "pre-breakfast, and will blame your husband at breakfast. "
        "Sir, you are the husband.",
        {"leftover": 6, "excuse": 6, "blame": 8, "twist": 9, "funny": 8},
    ),
    (
        "You reheated nothing, ate the cold soup from the pot, said "
        "the fridge looked lonely, and will blame your sister at "
        "breakfast. I keep the receipts.",
        {"leftover": 5, "excuse": 8, "blame": 7, "twist": 5, "funny": 6},
    ),
    (
        "At 3:11 you ate the birthday cake slice with a fork from "
        "the sink, called it quality control, and will blame Dad at "
        "breakfast. It was his cake.",
        {"leftover": 6, "excuse": 8, "blame": 9, "twist": 9, "funny": 9},
    ),
    (
        "You ate the last two chicken wings cold, blamed the sauce "
        "for calling you, and will blame your brother at breakfast. "
        "The bones are still in your pocket.",
        {"leftover": 9, "excuse": 7, "blame": 8, "twist": 9, "funny": 8},
    ),
    (
        "You ate cold pizza over the sink, called it preventing "
        "waste, and will blame the neighbor at breakfast. He does "
        "not have a key. You do.",
        {"leftover": 7, "excuse": 6, "blame": 4, "twist": 8, "funny": 7},
    ),
]

WEIGHTS = {"leftover": 2.0, "excuse": 2.0, "blame": 2.0, "twist": 3.5, "funny": 3.0}


def score(scores: dict) -> float:
    return sum(scores[k] * WEIGHTS[k] for k in WEIGHTS)


def pick_winner() -> str:
    eligible = [(line, s) for line, s in CANDIDATES if len(line) <= MAX_CHARS]
    assert eligible, "no candidate fits the character limit"
    winner, _ = max(eligible, key=lambda item: score(item[1]))
    return winner


def main() -> None:
    line = pick_winner()
    assert "\n" not in line and len(line) <= MAX_CHARS
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
