import os

# One sentence, 144 characters, punchline last: the resignation is
# mistaken for a slide deck, then someone asks for the editable file.

JOKE = (
    "I posted my resignation in the shared drive; by Friday, three "
    "departments had called it a great deck and one had asked for "
    "the editable version."
)


# The gate allows 1 to 199 characters; this line sits well inside it.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
