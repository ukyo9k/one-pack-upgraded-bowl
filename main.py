"""One Pack, One Seriously Upgraded Bowl.

Entry program for the make.fun competition
"One Pack, One Seriously Upgraded Bowl"
(https://make.fun/c/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4).

Writes one original recipe — a miso-peanut upgrade of a single pack of
instant noodles — to /output/entry.txt.

Python 3.13, standard library only. Deterministic: the same bytes are
written on every run. The text is 998 characters (limit: 1000), so it
passes the competition gate on every run.
"""

import os

ENTRY = """MISO-PEANUT BOWL, one pack instant noodles.
Broth boost: 1 tbsp peanut butter, 1 tsp miso, 1 tsp chilli crisp, 1 tsp vinegar, 1/2 lime.
Protein: 60 g chicken breast, sliced thin. Veg: 40 g spinach, 2 spring onions, 50 g bean sprouts. Egg: 1 large egg. Toppings: 1 tbsp crispy shallots, 1 tsp sesame.
Method: 1. Boil 500 ml water; cook egg 6\u00bd min, cool, peel, halve. 2. Add noodles and seasoning; 2 min, medium-high. 3. Add chicken; cook 2 min until white. 4. Low heat; whisk in peanut butter, miso, chilli crisp, vinegar; 30 s. 5. Add spinach and sprouts; 30 s until wilted. 6. Serve; top with egg, onions, shallots, sesame; squeeze lime over.
Variations: 1. Smoky tomato: swap miso for 1 tbsp tomato paste, 1/2 tsp smoked paprika. 2. Bacon: swap chicken for 2 rashers bacon, fried crisp, crumbled, + a second soft egg.
Tips: 1. Cook noodles 30 s under pack time; they finish in the broth. 2. Whisk peanut butter and miso off the boil; silky not grainy. 3. Lime and vinegar last; early acid dulls.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
