import os

RECIPE_LINES = [
    "Sunday in Palermo - my kitchen-table Coco Mademoiselle.",
    "",
    "I first mixed this on a rainy Sunday, chasing the orange-blossom air of a Palermo market stall, and it has been my signature ever since. You need 10 drops Sicilian orange, 6 bergamot, 4 May rose, 4 jasmine, 3 lychee, 4 patchouli, 3 vetiver, 3 vanilla, 4 white musk, 30 ml vodka or perfumer's alcohol, 5 ml water, a jam jar and a spray bottle.",
    "",
    "1. Pour in the alcohol. 2. Add the orange and bergamot, swirl, then the rose, jasmine and lychee, then the patchouli, vetiver, vanilla and musk. 3. Add the water, shake hard for 30 seconds and rest 1 hour. 4. Strain into the spray bottle through a coffee filter. Mist your wrists and wait a minute: bright orange first, then rose and lychee, then a warm patchouli-vanilla dry-down all evening.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    text = "\n".join(RECIPE_LINES)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
