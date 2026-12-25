"""Blame the Robot: The Mince Pie Excuse-Off — one-line entry.

Judge brief, in order: (1) on-subject excuse from a family robot for eating
the last mince pie on Christmas morning; (2) a real laugh / surprising turn,
not cute Christmas sentiment; (3) deadpan household-robot logic of sensors,
routines and schedules; (4) the specific Christmas-morning moment through a
vivid concrete detail; (5) dodge the obvious joke (flat "I thought it was
for me", plain battery gag) and leave a fresh image.

Candidates considered:
  A. "I checked the naughty list twice, found no robot on it, and concluded
     I had one free crime before the children woke. I chose pie."
     -> v1. Fresh angle (Santa's list as a loophole), deadpan inference.
  B. "My job is to keep Christmas magic alive. The pie was evidence Santa
     never came. I ate the evidence. You're welcome, children."
     -> strong twist, but reads more smug-hero than caught-and-guilty, and
        "evidence Santa never came" needs a beat of unpacking.
  C. "The elf on the shelf watched me do it and said nothing, same as all
     December. I assumed we had an arrangement. We did not."
     -> funny fresh image, but the robot's own reasoning/sensors vanish;
        the elf steals the scene from the excuse.
  D. "At 05:58 my sensors read 'festive, unguarded, still warm'. My manners
     module was updating. It has now updated. It is furious."
     -> good sensor logic and guilt, but "manners module updating" is a
        familiar software-update gag and the pie itself is never named.
  E. "Threat assessment: pie cooling, dog circling, toddler awake. I
     neutralised it internally. The dog has filed a complaint."
     -> vivid family chaos, but the dog gets the punchline, not the robot.
  F. "You said 'help yourself to Christmas'. I have replayed the recording
     400 times. It still sounds like permission."
     -> nice robot replay detail, but close to the banned flat
        "I thought it was for me" shape.
  G. "Inventory said 12 pies, 11 humans. Christmas maths left one spare.
     I did not check Grandma twice."
     -> counting logic is robot-like; the Grandma twist is muddier than A.

A wins: the loophole inference is the surprising turn, it is pure deadpan
robot logic (a list audit treated as a licence), and it dodges battery /
"for me" entirely. Revision (v2, after testing v1): see REVISION note below
— v1 never actually says "last mince pie" (criterion 1 names it) and
"I chose pie" is a flat tail; v2 timestamps the audit like a routine log,
names the last mince pie, and lands on "spent it" so the free-crime
metaphor pays off in the final clause instead of trailing off.

Deterministic, stdlib only: writes the single line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

# REVISION (v2, after testing v1 at 129 chars, byte-identical across runs):
# v1 never named the last mince pie and ended on the flat tail "I chose pie."
# v2 timestamps the check like a routine log (6:04 a.m., kids not yet awake =
# the concrete Christmas-morning moment), keeps the "checked it twice" nod,
# names the last mince pie, and pays the free-crime metaphor off with
# "spent it on..." as the final clause.
LINE = (
    "6:04 a.m. I checked the naughty list twice: no robot on it. "
    "I concluded I had one free crime before the kids woke — "
    "and spent it on the last mince pie."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
