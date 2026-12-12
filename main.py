import os

TEXT = (
    "4 stars: meals run 6 minutes late and he calls my barking 'feedback,' "
    "but he drops cheese under the table like it's a loyalty program."
)

MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS and "\n" not in TEXT
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
