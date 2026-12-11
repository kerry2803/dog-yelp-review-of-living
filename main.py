"""Write the dog's one-line Yelp review to /output/entry.txt."""

import os

ENTRY = (
    'Four stars. On his Zoom calls I am "the intern" under the desk; '
    "off camera he reads me his emails, pays me in cheddar, "
    "then sends them unchanged 9 times out of 10."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().strip()
    assert written == ENTRY, "entry.txt does not match the review line"
    assert 1 <= len(written) <= 199, "review line outside the 1-199 gate"


if __name__ == "__main__":
    main()
