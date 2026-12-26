# One-Line Recipe for the Perfect Bowl of Ramen

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/kampungamanah/ramen-b34/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/kampungamanah/ramen-b34/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

One sentence, 200 characters or fewer, that gives a complete ramen recipe
someone could cook tonight.

## The recipe

> Simmer 500ml stock, 1tbsp miso, 1tsp soy, 2 garlic cloves, 1tsp ginger 8min; cook 120g noodles 90s apart (clear broth), add 100g spinach 30s, top 6min egg, 2 spring onions, 1tsp chilli oil.

- **189 characters** — one sentence, comfortably under the 200 limit.
- **13 measured specifics** — every amount and time a cook needs:
  `500ml`, `1tbsp`, `1tsp`, `2 garlic cloves`, `1tsp`, `8min`, `120g`,
  `90s`, `100g`, `30s`, `6min`, `2 spring onions`, `1tsp`.
- **Complete bowl** — broth built and seasoned (stock, miso, soy, garlic,
  ginger), noodles timed, spinach wilted in, topping and chilli-oil finish,
  and the trick: noodles cooked apart so the broth stays clear instead of
  turning starchy.

## How it is chosen

`main.py` (standard library only) holds nine candidate one-line recipes —
miso-ginger, shoyu, tantanmen-style, vegetarian tare, garlic-oil, an
instant-noodle upgrade, and more — and scores each in-program:

- **Measured specifics** (regex over amounts, counts, and durations): 10
  points each.
- **Completeness**: 6 points per stage present — broth, seasoning,
  aromatics, noodles, greens/veg, topping, egg/protein, finish, trick.
- **Economy**: a small penalty per character past 160.
- **Hard gate**: anything over 195 characters or not exactly one sentence
  is effectively disqualified.

The winner is asserted to be ≤195 characters, carry ≥8 measured specifics,
and be a single sentence, then written to `/output/entry.txt` (falling back
to `./output/entry.txt` when `/output` is unavailable).

## Run

```sh
python3 main.py
```

Prints the ranked candidates with scores, character counts, and specifics,
then writes the winning recipe. Output is deterministic across runs.
