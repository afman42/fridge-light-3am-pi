import os


ENTRY_TEXT = "I lit the spaghetti you swore was 'for lunch tomorrow,' watched you blame the cat at breakfast, and kept your secret — because you left me the last meatball."


def validate(text):
    if not 1 <= len(text) <= 160:
        raise ValueError("Text must contain 1 to 160 characters")
    if any(character in text for character in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("Text must be a single line")
    if not text.endswith("."):
        raise ValueError("Text must end with a period")


def main():
    assert 1 <= len(ENTRY_TEXT) <= 160
    validate(ENTRY_TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output:
        output.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
