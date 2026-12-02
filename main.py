"""Write the microwave excuse entry to /output/entry.txt."""

import os

ENTRY = "I retired as a microwave on Tuesday and work as a salad spinner now, so your soup is just going around cold."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length out of range: {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {out_path}")
    print(text)
    print(f"length: {len(text)}")


if __name__ == "__main__":
    main()
