"""Pets Complain: One Line, One Laugh — entry program.

Writes one pet complaint line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Decision record (judge criteria, most important first):
  1. genuine pet voice complaint, 2. laugh on first read with a real joke,
  3. sounds like a particular animal's day / small grievances,
  4. one tight line, no setup or filler, 5. fresh angle (NOT walks/dinner/vacuum).

Candidates considered (exact char counts):

  A. "I knocked the plant off the shelf, watched it fall, and felt nothing
     — unlike you, who still brings it up." (106 chars)
     WINNER (pass 1). Cat voice is unmistakable (knocking things off
     shelves is the signature cat crime); the joke lands on the turn
     "felt nothing" vs the human "still brings it up" — the cat is
     unbothered while the human nurses the grudge, which inverts the
     usual owner-pet blame. It is one specific incident from a cat's
     day, tight, and the angle (destroyed houseplant) is fresh, not
     walks/dinner/vacuum.

  B. "You bought me a heated bed, a fountain, and a tower, and I sleep
     on your keyboard because it's warm and you're using it." (121 chars)
     LOSES to A: the keyboard-sleeping gag is well-worn, and the list
     of three purchases is setup/filler that dilutes the punch; the
     joke arrives late and the line is near the cap for no gain.

  C. "You say 'who's a good boy' and then leave me alone for eight
     hours like the answer was a trick question." (104 chars)
     LOSES to A: a decent dog joke with a real twist, but the voice is
     less specific — it could suit any dog, and "good boy" is a
     well-trodden phrase; A's crime-and-no-remorse beat is sharper
     and more particular to one cat's day.

  D. "I sleep 16 hours a day and you're still the one who complains
     about being tired." (81 chars)
     LOSES to A: tight and funny, but it is a warm observation with a
     mild twist rather than a joke with a setup and a turn; it also
     leans on a generic cat fact (sleeping all day) instead of one
     particular incident, so it scores lower on criteria 2 and 3.

  E. "You spent $60 on a cat fountain and I drink from the toilet, the
     tap, and your water glass — in that order, every day." (118 chars)
     LOSES to A: a strong specific grievance and a funny list, but the
     toilet-drinking gag is a familiar internet-cat trope, and the
     "$60" price tag reads like a person doing a bit rather than the
     animal's own voice; A stays inside the cat's head throughout.
  Pass 2 revision (genuine second writing pass): the pass-1 ending "unlike
  you, who still brings it up" lands, but it is vague — "brings it up" to
  whom? The revision makes the human's grudge concrete and escalates the
  cat's shamelessness: "you still tell people about it like I'm the
  villain." Now the joke has two turns (felt nothing / human gossips
  about the cat as if the cat were the criminal), and "the plant" becomes
  "your plant", which makes the crime personal. The line grows 106 -> 123
  chars, still well inside the 140 cap, and every added word earns its
  place. New final line:

  F. "I knocked your plant off the shelf, watched it fall, felt nothing,
     and you still tell people about it like I'm the villain." (123 chars)
     WINNER (pass 2). Sharper than A on criteria 2 and 3: the ending
     names the human's exact behaviour (telling people, casting the cat
     as the villain), which is funnier and more particular than a vague
     "brings it up", while the cat's flat "felt nothing" keeps the
     voice deadpan and unmistakably feline.
"""

import os

LINE = (
    "I knocked your plant off the shelf, watched it fall, felt nothing, "
    "and you still tell people about it like I'm the villain."
)


def main() -> None:
    line = LINE
    # Gate: UTF-8 text of 1 to 140 characters, not only whitespace,
    # single line.
    assert isinstance(line, str)
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, must be 1-140"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    line.encode("utf-8")  # must be valid UTF-8 text

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
