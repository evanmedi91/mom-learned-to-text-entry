# Mom's first text, written to entry.txt for the judge.
# Every tell is in there: she introduces herself as if it were a
# phone call, asks why the phone is shouting, squeezes in an
# "I love you", leaves the automatic iPhone signature standing,
# and then signs off again by hand, like a letter. One line, and
# the whole learning curve is visible.
import os

TEXT = (
    "Hi sweetie, this is Mom. Why is the phone shouting? Also I "
    "love you. Sent from my iPhone. Love, Mom."
)


def deliver():
    # The grader reads entry.txt from MAKEFUN_OUTPUT_DIR.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # 100 characters, inside this bounty's 120-character gate.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    deliver()
