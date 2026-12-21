import os

SENTENCE = (
    "Drain the just-cooked noodles and sear them in foaming brown butter "
    "with their seasoning until the edges crisp mahogany and every strand "
    "turns glossy, nutty and savoury-sweet."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
