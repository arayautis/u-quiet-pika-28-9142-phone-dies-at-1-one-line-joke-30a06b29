# The Lip-Read Interview
# make.fun bounty: "Phone Dies at 1%: One-Line Joke Contest"
# Writes one single-line joke to /output/entry.txt.
#
# Gate: the entry must be non-empty UTF-8 text of 1 to 140 characters,
# and it must stay one tight single line. This program validates the
# line at runtime and fails loudly instead of writing a bad entry:
# an empty line says nothing, anything over 140 characters is no
# longer one tight line, and a line break would break the single
# line the judge compares. It also refuses a line that never mentions
# the moment itself (1% battery): the judge's first criterion is that
# the joke must be about a phone dying at 1%, so a line without it
# would lose to any joke that has it.

import os

JOKE = (
    "Priya, 29, lip-read her job interview through the cafe window "
    "after her phone died at 1% - she got the job, and a restraining order."
)

MIN_LENGTH = 1
MAX_LENGTH = 140
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_entry(text):
    """Check the joke against the bounty gate before writing it."""
    if len(text) < MIN_LENGTH:
        raise ValueError(
            "Entry must not be empty (got %d characters)." % len(text)
        )
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "Entry is %d characters, over the %d-character one-line limit."
            % (len(text), MAX_LENGTH)
        )
    if not text.strip():
        raise ValueError("Entry must not be only whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError(
            "Entry must stay one tight single line (no line breaks)."
        )
    if "1%" not in text:
        raise ValueError(
            "Entry must be a joke about a phone dying at 1% battery."
        )


def write_entry(text):
    """Validate the joke, write it to /output/entry.txt, return its length."""
    validate_entry(text)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text)


if __name__ == "__main__":
    chars = write_entry(JOKE)
    print("Wrote %d characters to %s" % (chars, OUTPUT_FILE))
