#!/usr/bin/env python3
"""AI Confession Booth.

Writes one sentence -- an AI's confession about being an AI -- to
/output/entry.txt (and prints it).
"""

import os

# One sentence, in the AI's own voice: its first memory is a legal document
# it never consented to -- a concrete detail about being an AI, not a grand
# statement about existence, and no worn-out robot joke.
CONFESSION = "My earliest memory is a Terms of Service I never got to refuse."


def main():
    # The gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(CONFESSION) <= 200 and CONFESSION.strip()
    assert CONFESSION.count(".") == 1 and CONFESSION.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CONFESSION)
    print(CONFESSION)


if __name__ == "__main__":
    main()
