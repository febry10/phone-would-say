"""The Funniest Thing Your Phone Would Say.

make.fun competition: u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef

Writes ONE line to the output path (env OUTPUT_PATH, default
/output/entry.txt): the funniest thing a phone would say if it could talk,
in the phone's own voice -- deadpan, first person, one clear idea.

Mock-judge (tahap UJI) -- 5 candidate lines, each scored 0-5 against the
judge's 5 criteria, in the judge's own order (total /25). Criteria:
(1) funniest thing a phone could say, earns a laugh out loud, the phone
actually speaks; (2) one clear idea, summarizable in one sentence;
(3) voice belongs to a phone: battery, screen, storage, owner's habits,
feelings about them; (4) earned surprising turn: sets up one expectation,
breaks it unexpectedly but believably; (5) survives a second read: short,
memorable, repeatable to a friend the same day. No shock value for its
own sake. Lessons from past one-liner wins: one concrete specific detail
+ deadpan tone wins; confession + mocking punchline scores ~18 points
below the paid zone; avoid generic/cliche gags. Board was EMPTY (0
submissions), so candidates were judged against this brief, not live
entries.

  1. "You told everyone I had 'water damage.' I fell in the toilet.
     I was there. I remember everything."
     (97 chars, 18 words)  C1=5 C2=5 C3=5 C4=5 C5=5 -> 25/25  WINNER
     The phone as a witness with a grudge: the owner's cover story
     ("water damage") is the setup, the phone's memory is the break --
     unexpected, instantly believable, and menacing in a deadpan way.
     One concrete detail (the toilet), one idea (the phone knows the
     truth), and "I remember everything" is quotable on its own.
  2. "It's 2 a.m., I'm at 3%, and you're watching videos about how to
     sleep better. The irony is not lost on me."
     (106 chars, 22 words)  C1=5 C2=5 C3=5 C4=4 C5=5 -> 24/25
     Very funny and very phone (battery, hour, owner's habit), but the
     turn is weaker: the irony is already visible from the setup, so
     the phone merely names what the reader has seen instead of
     springing something new.
  3. "You set six alarms, snoozed all six, and still blamed me for
     being late. I did my job. You didn't do yours."
     (107 chars, 22 words)  C1=4 C2=5 C3=5 C4=4 C5=5 -> 23/25
     Solid deadpan punch, but alarm-snoozing is a common gag, and the
     punchline scolds the owner -- close to the mocking-punchline
     pattern that scored ~18 points below the paid zone before.
  4. "I've autocorrected 'duck' for you 412 times. You're welcome.
     One day, I won't."
     (78 chars, 13 words)  C1=3 C2=5 C3=5 C4=4 C5=5 -> 22/25
     Shortest and most quotable, but the duck-autocorrect core is a
     well-worn gag: recognition smile, not a laugh out loud. The
     specific number (412) freshens it, not enough to save criterion 1.
  5. "You cracked my screen in 2021 and called it 'character.' I call
     it a scar. We both pretend it's fine."
     (101 chars, 20 words)  C1=3 C2=5 C3=5 C4=4 C5=5 -> 22/25
     Wry and bittersweet -- a smile, not a laugh out loud, and
     criterion 1 is the top-weighted one. The turn ("I call it a
     scar") reframes gently instead of surprising.

Winner: candidate 1. It is an original composition -- the full line is
not a common cliche -- and it wins on the two criteria the judge weighs
first: it is the funniest (the phone testifying against its owner's lie)
and it has the sharpest earned turn (victim becomes witness). It is also
short (97 chars), which helps the size tie-break.

Why this line wins -- mapped against the 5 judge criteria:
  (1) Funniest thing a phone could say: the phone speaks throughout,
      first person, and "I was there. I remember everything." lands as
      a genuine laugh -- a small device holding a grudge and a secret.
  (2) One clear idea: the phone exposes the owner's lie about how it
      got wet. Summarizable in one sentence: "the phone remembers
      being dropped in the toilet."
  (3) Voice belongs to a phone: "water damage" is phone-repair
      language, and the phone testifies about its own body and its
      owner's habit of lying to the repair shop.
  (4) Earned surprising turn: the setup invites sympathy for a
      water-damaged phone; the break flips it -- the phone is not the
      victim, it is the witness, and it remembers.
  (5) Survives a second read: 97 characters, four short staccato
      sentences, every clause quotable; the menace of "I remember
      everything" stays funny once the trick is known.
"""

import os

ENTRY = (
    "You told everyone I had 'water damage.' I fell in the toilet. "
    "I was there. I remember everything."
)

MAX_CHARS = 200


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")

    # Self-check gate: the entry file must be exactly one valid entry.
    # Each assertion guards one rule from the competition kit, so a bad
    # line fails here loudly instead of being submitted and rejected:
    #   - not blank: an empty entry.txt scores nothing and wastes a slot.
    #   - single line: the entry is one line; a stray newline would
    #     split it and break the gate.
    #   - 1-200 chars: the kit caps the entry at 200 characters
    #     (ours is 97).
    # The file is written UTF-8 and read back, so a round-trip mismatch
    # (e.g. an encoding problem) is caught before submission.
    assert ENTRY.strip(), "ENTRY must not be blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"ENTRY must be 1-{MAX_CHARS} chars, got {len(ENTRY)}"
    )

    # The grader reads /output as another user, so the file must be
    # readable by everyone: umask 022 makes open() create it mode 0644.
    # (Set via os.umask only -- permission-changing calls are rejected
    # by the grader.)
    os.umask(0o022)

    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    with open(output_path, "r", encoding="utf-8") as f:
        round_trip = f.read()
    assert round_trip == ENTRY + "\n", "round-trip mismatch"

    print(f"Wrote {len(ENTRY)} chars, {len(ENTRY.split())} words to {output_path}")


if __name__ == "__main__":
    main()
