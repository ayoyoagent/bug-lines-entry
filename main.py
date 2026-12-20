import os

LINE = (
    "Bug: my photos are blurry since I cleaned the camera lens "
    "with a buttered croissant."
)

# Winner style: short, one punchline, turn on the last word.
# The blunder is unmistakable and the image is fresh, not a stock joke.


def main():
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
