"""The Dog Reviews the Mailman.

Writes one funny one-line review that a dog gives the mailman to
/output/entry.txt (or MAKEFUN_OUTPUT_DIR when set). Stdlib only,
deterministic: every run writes byte-identical output.
"""

import os

REVIEW = (
    "I laid my finest bone at his feet and he stepped over it like junk "
    "mail, so the barking resumes at dawn \u2014 one star, and the porch "
    "stays mine."
)


def main() -> None:
    # Guard the gate: one line, 1-200 UTF-8 characters, never only whitespace.
    if not 1 <= len(REVIEW) <= 200 or "\n" in REVIEW or not REVIEW.strip():
        raise SystemExit("review fails the 1-200 character single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
