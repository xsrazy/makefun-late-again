"""make.fun one-liner entry: Late Again, Funniest One-Line Excuse.

Writes a single original line, the funniest excuse for being late to work,
to $MAKEFUN_OUTPUT_DIR/entry.txt as bytes, with no trailing newline.
Deterministic: no randomness, no clock, no network.

Candidates (all one sentence, first-person voice of someone late for work,
1-159 chars):

1. (90) "I got locked out by my own cat, who sat on the keys, looked at
   me, and went back to sleep."
2. (134) "A film crew closed my street to shoot a scene about a man late
   for work, and they would not let me through until the take was
   perfect."
3. (93) "My neighbour asked me to hold his ladder while he fixed his
   roof, and then he fixed his roof."
4. (121) "I tried to take a shortcut through the park and got recruited
   as a goalkeeper by a five-a-side team that was a man short."
5. (129) "My smart lock updated overnight and decided I was a guest in
   my own flat, so I had to talk my own front door into letting me
   out."
6. (121) "The bus driver recognised me from yesterday, waved back, and
   drove straight past because he thought I was waving goodbye."
7. (122) "I stopped to help a man push his car out of the road and he
   thanked me by offering me his car, which also would not start."
8. (113) "A swan was standing in the middle of the road and by law you
   have to wait for the swan, so I waited for the swan."

Head-to-head (judge criteria in order: reads as an excuse for being late
to work and is funny in one line with nothing after it to explain; earns
its laugh in the words themselves; keeps a straight face, sounding like
something a person would actually say to a boss while stretching the
truth; finds a premise the rest of the field is unlikely to use, rather
than the alarm, the traffic or the dog; stays tight, with nothing bolted
on): candidate 2 wins. Its premise is a real, believable delay (a street
closed by a film crew) and its twist is one clean irony: a scene about a
man late for work is what made a real man late for work. The joke lands
entirely inside the line, with no setup and no explanation needed.
Runner-up 3 is the driest and tightest, but its lateness is only implied
("and then he fixed his roof") so a boss has to do the arithmetic; 1 is
charming and the cat is fresh, but a cat sitting on the keys is a meme
the field may also reach for; 8 has a good deadpan repetition, but "by
law you have to wait for the swan" invites a follow-up question before a
boss believes it; 6 is a neat paradox, but the bus is a familiar excuse
family; 7 stacks a second beat ("which also would not start") and loosens
the line; 5 stretches believability with a front door that needs talking
to; 4 is fun but the least believable thing to tell a boss. None of the
eight is a stock excuse (alarm, traffic, dog, overslept) retold straight:
each reframes the delay, and 2 reframes it the furthest while staying the
most believable, with a premise no other entrant is likely to use.

Why 2 beats the field head-to-head, criterion by criterion: (1) it is
unmistakably an excuse for being late to work, the street closed in the
first clause and the wait for the take in the last word; (2) the humour
is one turn, fiction about lateness causing real lateness, and the
listener completes it without being told; (3) it stays straight-faced
throughout, the kind of apology a person could actually give a boss
while trying not to smile; (4) the image is fresh, a film crew as a
traffic jam, not a retold office joke; (5) at 134 characters it is short
enough to say in one breath, every word earning its place.
"""

import os

LINE = ("A film crew closed my street to shoot a scene about a man late "
        "for work, and they would not let me through until the take was "
        "perfect.")

# Gate, checked at import time so a bad line fails fast instead of
# writing an invalid entry: the sealed scorer requires UTF-8 text of 1-159
# characters, not only whitespace, and the judge requires a single sentence
# that is an excuse for being late to work. One trailing period is the whole
# sentence: there is no second sentence, no hashtag, no stage direction.
assert 1 <= len(LINE) <= 159, "line must be 1-159 characters"
assert LINE.strip(), "line must not be blank"
assert "\n" not in LINE, "line must be a single line"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"


def write_entry(out_dir):
    """Write LINE to entry.txt in out_dir, world-readable (mode 0644).

    The grader collects the output as a different user than the one the
    program runs as, so the file must be readable by everyone: mode 0644.
    The output folder itself is left alone: in the grader it is a mount
    owned by root, and chmod on it raises EPERM and fails the run, so only
    the file is chmodded. Writing bytes (not text) keeps the file exactly
    LINE with no trailing newline and no platform newline translation.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main():
    # MAKEFUN_OUTPUT_DIR is honoured when set; default is /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
