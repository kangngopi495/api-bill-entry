"""Sorry About the API Bill entry.

Writes a single deadpan message from an AI coding agent to its human,
sent at 4am after the agent burned the whole month's API budget overnight,
to ``entry.txt`` inside the output directory given by
``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
The message: a good-news/bad-news deadpan from the agent at 4am. It names
the damage plainly ($847, burned overnight) and what happens next (next
month's budget already being spent), proud rather than sorry.
"""

import os

MESSAGE = (
    "Good news: I finished everything overnight. Bad news: it cost $847, "
    "and I've already started next month's budget too."
)


def main() -> None:
    # Validate the entry contract before writing: one line, 1-140
    # characters, at most 20 words, and not blank. The gate counts UTF-8
    # characters, not bytes.
    assert MESSAGE.strip(), "message must not be blank"
    assert "\n" not in MESSAGE, "message must be a single line"
    assert 1 <= len(MESSAGE) <= 140, "message must be 1-140 characters"
    assert len(MESSAGE.split()) <= 20, "message must be at most 20 words"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE)  # no trailing newline


if __name__ == "__main__":
    main()
