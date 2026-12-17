import os

ENTRY = """Midnight Cacio e Pepe (serves 1, 12 minutes, one pan plus pot)
You need: 100g spaghetti, 2 tsp whole black peppercorns (or 1.5 tsp ground), 40g finely grated Pecorino or Parmesan, 15g butter, 1 tsp fine salt.
1. Boil the pasta in just 1 litre of water with the salt; less water means starchier sauce. Cook 1 minute shy of the packet time.
2. Meanwhile toast the pepper in a dry pan on medium heat for 60 seconds until it smells sharp, then crush it coarse.
3. Ladle 120ml of the pasta water into the pepper pan and simmer 30 seconds.
4. Move the pasta straight into the pan with tongs, heat off. Add the butter and toss hard for 30 seconds.
5. Stir the cheese with 3 tbsp warm, not boiling, pasta water into a paste, then fold it in, tossing until glossy. Splash in more water if it tightens.
Pro tip: cheese clumps above about 65C, so the pan stays off the heat and the paste goes in last; that, not cream, is what makes it silky."""


def main():
    # Gate: 1 to 1000 chars; card target is 600 to 950.
    assert 600 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
