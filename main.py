"""Funniest Robot Vacuum Dating Bio - make.fun entry.

Writes a single-line dating-app bio, as written by a robot vacuum
cleaner about itself, to entry.txt.

Pure standard library, deterministic, no network, no randomness:
the same bio is written on every run.
"""

import os

# The bio: a robot vacuum's dating-app pitch. Its loyalty joke is built
# for this machine - a vacuum always returns to its dock - and the turn
# ("literally never leaves") lands at the very end.
BIO = (
    "Looking for someone to come home to. I eat off the floor, "
    "chase dust bunnies, and always return to my dock. "
    "A guy who literally never leaves."
)

MAX_CHARS = 160


def validate(text):
    """Check the bio meets the competition gate: one line, 1-160 chars."""
    if not isinstance(text, str):
        raise ValueError("bio must be text")
    if not text or not text.strip():
        raise ValueError("bio must not be empty or only whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("bio must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "bio is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    return text


def resolve_output_dir():
    """Pick the first writable output directory, in priority order."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append("out")
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            probe = os.path.join(directory, ".write-test")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("")
            os.remove(probe)
            return directory
        except OSError as error:
            last_error = error
    raise OSError("no writable output directory found: %s" % last_error)


def main():
    bio = validate(BIO)
    directory = resolve_output_dir()
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(bio)
    # Read back what was written and confirm it is exactly the bio:
    # a truncated or altered file must fail loudly, never silently.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != bio:
        raise ValueError("entry.txt does not match the validated bio")
    print("wrote %s (%d characters)" % (path, len(bio)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
