"""The Soup Must Not Spill.

A bus that sails past a waiting passenger owes an explanation,
and this one gives it in its own voice: it saw the wave, it
weighed the options, and it chose the soup. Somewhere in row
three a man has balanced a full bowl of tomato soup on his
knees, the way people do when they trust public transport far
more than public transport has ever earned. One firm brake
and his trousers become lunch.

So the bus keeps rolling. Not out of cruelty, and not out of
schedule-worship either, but out of a very specific mercy:
the passenger at the stop loses a bus, while the passenger
aboard keeps his dignity, his soup, and his trousers. The
excuse is one sentence because a bus explaining itself at
length would only sound like it was enjoying it.

Running this program writes that one sentence, exactly, to
/output/entry.txt as UTF-8. It uses only the standard
library, works offline, and writes the file directly
(world-readable, mode 0644) so any grader user can read it
back afterwards.
"""

import os
import sys

# The excuse itself, split across lines only for readability;
# concatenated it is one single sentence. Every clause earns
# its place: the wave seen in the mirror, the soup balanced
# on knees, and the trousers that must not become lunch.
ENTRY = (
    "I saw you waving in my mirror, but the man in row three "
    "had just balanced a full bowl of tomato soup on his knees, "
    "and one firm brake would have turned his trousers into lunch."
)


def output_path():
    """Where the grader reads the entry from.

    The harness sets MAKEFUN_OUTPUT_DIR; outside the grader
    the same default, /output, keeps local runs identical to
    graded ones. The file name is always entry.txt.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check_entry(text):
    """Hold the excuse to one sentence on one line.

    The brief asks for a single sentence spoken by the bus
    itself: a second sentence, or a line break, sinks it.
    The shipped excuse stays a single line ending in one
    full stop, long enough for the soup to be balanced and
    the trousers to be threatened, short enough to land.
    """
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # must round-trip as UTF-8
    return text


def write_entry(text):
    """Write the excuse where the grader looks, world-readable.

    The file is written directly to its final path, never
    through a temporary file, and chmodded 0644 before
    exiting so the grader user (who is not the owner) can
    always read what was written. The output folder is
    created first when it does not already exist, because
    the program may be run from any working directory.
    """
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main():
    """Validate the excuse, then write it out unchanged.

    No arguments, no input, no network: the whole program is
    the one sentence and the promise that it lands exactly
    as written, a single line, in the file the grader reads.
    The bus gets the last word, and the last word is soup.
    """
    write_entry(check_entry(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
