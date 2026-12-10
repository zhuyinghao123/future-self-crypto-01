"""Letter to Your Future Self: One Crypto Lesson: a program that writes one text to /output/entry.txt.

The competition's harness runs this program in a sandbox; it writes the
entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and also prints it to stdout.
"""

import os

SENTENCE = "Dear future me, the coin you bought because a stranger's screenshot showed green candles was never an investment, it was a lottery ticket with extra steps — next time, if you can't explain it in one sentence, don't buy it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
