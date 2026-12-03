# office-joke-01 entry (Python 3.13, standard library only): writes one fixed
# one-line joke about office life to /output/entry.txt.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# The gate takes UTF-8 text of 1 to 200 characters that is not only white
# space, and the judge reads exactly the bytes written, so the joke is
# written with no trailing line end.
#
# Candidate jokes considered (all original, one line, office life):
#   - "I asked HR if I could expense my therapy and they said only if the
#     trigger is a work email, so I forwarded them my inbox."
#   - "My commute is 40 minutes of podcasts about quitting my job, which
#     I listen to on my way to my job."
#   - "Our standup is 15 minutes, exactly how long it takes everyone to
#     realise nobody did anything yesterday."
# Chosen: the open-plan one below. Its twist is the contrast between
# knowing a coworker's most private life details and not knowing his
# last name -- a situation only an open-plan office creates, no setup,
# no recycled printer/Monday/meeting punchline.

import os
from pathlib import Path

JOKE = (
    "The open-plan office is great: I now know my coworker's entire "
    "divorce proceedings and still don't know his last name."
)


def main() -> None:
    # The gate takes 1 to 200 UTF-8 characters, one line, not only white
    # space; fail loudly here rather than shipping an invalid entry.
    if not 1 <= len(JOKE) <= 200 or "\n" in JOKE or not JOKE.strip():
        raise ValueError("JOKE must be one line of 1 to 200 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
