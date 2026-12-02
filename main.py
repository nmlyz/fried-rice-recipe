"""Golden salted-yolk and lap cheong fried rice.

Writes one complete fried rice recipe to entry.txt inside the output
directory (MAKEFUN_OUTPUT_DIR, default /output). The recipe is a
fixed string, so every run writes byte-identical output.
"""

import os

RECIPE = """GOLDEN SALTED-YOLK & LAP CHEONG FRIED RICE
Serves 2 | Prep 10 min | Cook 12 min

RICE: 400 g day-old jasmine rice, cold.
SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tsp Shaoxing wine, 1/2 tsp sugar, white pepper.
PROTEIN: 2 lap cheong, diced.
EGG: 2 eggs, beaten, + 1 yolk; 1 salted duck yolk, crumbled.
VEG & AROMATICS: 2 spring onions, sliced; 1 garlic clove, minced; 1 tsp ginger; 1/2 cup peas.

1. Rub the yolk through the cold rice.
2. Wok on high, 1 tbsp oil; fry sausage 2 min till fat renders.
3. Add garlic, ginger, peas; 30 sec.
4. Push aside; scramble eggs 30 sec, shred.
5. Add rice; press flat, sear 2 min untouched, then toss 2 min.
6. Sauce round the edge; toss 1 min.
7. Fold in salted yolk, spring onions; serve.

VARIATIONS: char siu + fried egg; or kimchi + gochujang.
TIPS: cold day-old rice stays separate. Sear untouched for wok hei. Sauce at the edge, not on the rice, keeps it dry.
"""

OUT_NAME = "entry.txt"


def write_recipe() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(f"Wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    write_recipe()
