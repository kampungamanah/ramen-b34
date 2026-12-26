#!/usr/bin/env python3
"""Pick the best one-sentence ramen recipe from scored candidates.

Scoring rewards what a cook needs tonight: measured amounts and times,
every stage of the bowl (broth, seasoning, noodles, greens, topping,
finish, and one memorable trick), and economy of characters.
Standard library only; deterministic output.
"""

import os
import re

CANDIDATES = [
    # Miso-ginger bowl, noodles cooked apart so the broth stays clear.
    "Simmer 500ml stock, 1tbsp miso, 1tsp soy, 2 garlic cloves, 1tsp ginger "
    "8min; cook 120g noodles 90s apart (clear broth), add 100g spinach 30s, "
    "top 6min egg, 2 spring onions, 1tsp chilli oil.",
    # Same idea without the ginger and the clear-broth trick spelled out.
    "Simmer 500ml chicken stock with 1tbsp miso, 1tsp soy, 2 garlic cloves "
    "8min; cook 120g noodles 90s apart, add to broth with 100g spinach 30s, "
    "top 6min egg, 2 spring onions, 1tsp chilli oil.",
    # Egg-first version with corn; no greens timing, weaker finish.
    "Boil 6min egg, chill 2min; simmer 500ml stock, 1tbsp miso, 1tsp soy, "
    "1tsp sesame oil 5min, cook 120g noodles 90s separately, combine, top "
    "egg, 50g corn, 2 spring onions, chilli oil.",
    # Shoyu bowl: precise, but no trick and no greens.
    "Simmer 600ml chicken stock, 2tbsp soy, 1tbsp mirin, 1tsp sugar, 2 garlic "
    "cloves 10min; cook 130g noodles 2min, drain into broth, top 6min egg, "
    "80g sliced pork, 2 spring onions, 1tsp sesame oil.",
    # Spicy tantanmen-style; rich but long and short on timings.
    "Fry 100g pork mince with 1tbsp chilli bean paste 4min, add 400ml stock, "
    "200ml soy milk, 1tbsp tahini, 1tsp soy, simmer 3min, cook 120g noodles "
    "90s, combine, top pork, 2 spring onions, chilli oil.",
    # Instant-noodle upgrade; cookable but thin on broth building.
    "Boil 500ml water, whisk in seasoning packet, 1tsp soy, 1tsp sesame oil, "
    "cook noodles 2min with 50g frozen peas, top 6min egg, 2 spring onions, "
    "1tsp chilli oil, rest 1min.",
    # Vegetarian miso; good depth, no egg, trick is the tare in the bowl.
    "Whisk 1tbsp miso, 1tsp soy, 1tsp tahini in bowl; simmer 500ml vegetable "
    "stock, 2 garlic cloves, 1tsp ginger 8min, cook 120g noodles 90s apart, "
    "combine, top 100g tofu, 50g corn, 2 spring onions.",
    # Garlic-oil (mayu) bowl; memorable trick, fewer measured seasonings.
    "Fry 4 sliced garlic cloves in 2tbsp oil 3min until dark; simmer 500ml "
    "pork stock, 1tbsp soy 5min, cook 120g noodles 90s, combine, top 6min "
    "egg, 80g pork, 2 spring onions, garlic oil.",
    # Minimal weeknight bowl; fast but vague where it matters.
    "Simmer 500ml stock with soy and garlic 5min, cook 120g noodles 90s, add "
    "spinach, top with a boiled egg, spring onions and chilli oil, serve hot.",
]

# A measured specific: a number bound to a unit, a count of a named item,
# or a duration. These are the checkable details a cook can follow.
SPECIFIC = re.compile(
    r"\d+(?:\.\d+)?\s?(?:ml|l|g|kg|tbsp|tsp|min|s)\b"
    r"|\d+\s+(?:garlic cloves|spring onions|egg|eggs)\b"
)

# Stages a complete bowl needs, each matched by its vocabulary.
STAGES = {
    "broth": r"\b(?:stock|broth|water)\b",
    "seasoning": r"\b(?:miso|soy|mirin|tahini|seasoning)\b",
    "aromatics": r"\b(?:garlic|ginger)\b",
    "noodles": r"\bnoodles\b",
    "greens_or_veg": r"\b(?:spinach|corn|peas|tofu)\b",
    "topping": r"\btop\b",
    "egg_or_protein": r"\b(?:egg|pork|tofu)\b",
    "finish": r"\b(?:chilli oil|sesame oil|garlic oil)\b",
    "trick": r"\b(?:apart|separately|clear broth|rest|in bowl|until dark)\b",
}


def specifics(text):
    return SPECIFIC.findall(text)


def one_sentence(text):
    """Exactly one sentence: a single terminal full stop, no newlines."""
    return (
        "\n" not in text
        and text.endswith(".")
        and text.count(".") == 1
        and not re.search(r"[!?]", text)
    )


def score(text):
    """Measured detail and completeness first, economy as tie-break."""
    found = specifics(text)
    stages = sum(1 for pat in STAGES.values() if re.search(pat, text))
    points = len(found) * 10 + stages * 6
    points -= max(0, len(text) - 160) * 0.15  # economy past a tight line
    if len(text) > 195 or not one_sentence(text):
        points -= 1000  # hard gate: one sentence, comfortably under 200
    return points


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0]

    assert len(CANDIDATES) >= 8, "need at least eight candidates"
    assert len(winner) <= 195, f"winner too long: {len(winner)} chars"
    assert len(specifics(winner)) >= 8, "winner needs >=8 measured specifics"
    assert one_sentence(winner), "winner must be exactly one sentence"

    for text in ranked:
        print(f"{score(text):7.2f}  {len(text):3d} chars  "
              f"{len(specifics(text)):2d} specifics  {text}")
    print(f"\nWinner: {len(winner)} chars, "
          f"{len(specifics(winner))} specifics: {specifics(winner)}")

    # The grader reads /output/entry.txt; fall back to ./output locally
    # when /output is absent or not writable.
    for out_dir in ("/output", "output"):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(winner + "\n")
            break
        except OSError:
            if out_dir == "output":
                raise
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
