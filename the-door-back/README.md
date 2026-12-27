# The door back

**If you judge people only by their record, never losing an innocent person for good and never losing a changed person for good are the same demand.**

People slip. Cheats do wrong on purpose. Whoever judges them sees only what was done, never why.

- An *ordinary person* does wrong now and then, with the same small chance each round.
- A *rule* looks at the record so far and decides who is in and who is out.
- *Lost for good* means out from some round on and never in again.

**Claim.** For every rule that sees only the record, these two say the same:

- **(J)** An ordinary person is never lost for good.
- **(M)** Whoever becomes an ordinary person, whatever they did before, is never lost for good.

**Why.** (M) contains (J): take someone who was ordinary from the start. For the other direction, take someone who changes today with a terrible record. An ordinary person could have had that same record by bad luck or false accusation. The chance is tiny, but it isn't zero. From today on both behave alike, and the rule sees the same record. If it could lose the changed one for good, it could lose the ordinary one too, and (J) says it can't.

So whoever insists, without any exception, that no innocent person is ever lost for good has already promised a way back to everyone who truly changes.

## What it does not say

- It binds only those who accept no exception at all. "One innocent in a million is acceptable" escapes it. [NOTE.md](NOTE.md) says what that costs.
- It is about endless time. In a fixed span, someone who changes near the end may not be back yet.
- It is about judging many ordinary wrongs from a record. Some single acts are so dangerous that a person has to be kept away at once and, if need be, for good. A way back into a group is never a right to come back into the life of someone who was hurt.
- That no innocent person may be lost for good is a moral premise. The proof does not supply it.

## Does that hand the group to cheats?

No. If conduct can still be seen from a safe distance, one rule never loses an ordinary person for good, in the end lets the changed back in, and stops steady cheats. In a simulation with 10,000 rounds, a steady cheat did 4.5 wrongs with the door and 4.5 without it. Someone who behaves only while outside did 33 instead of 3. That is the price of the door.

## What is new

Most of this is old. The rule that stops cheats and spares the careful goes back to Rubinstein (1979) and to Rubinstein and Yaari (1983), with a remark they credit to Aumann and Neyman. The step behind the claim above is standard in the study of reputations. I did not find the claim itself stated anywhere in two rounds of web searching, which is weak evidence that it is new. If you know an earlier source, please open an issue.

## Files

- [The Door Back.pdf](The%20Door%20Back.pdf): the whole argument as a book of 62 pages in plain words, for readers without mathematics. Written by Gemini from the note, checked by Claude. Chapter 10 is about what this has to do with God.
- [NOTE.md](NOTE.md): exact statements, proofs, objections, sources, and a separate section on what this does and does not say about Christianity.
- `check/trial.py`: the simulation. `check/line.py`: where the dividing line falls. Both need Python 3 and NumPy, and their saved outputs are next to them.

Published by Brandon Lang, who asked the question. Research, proofs and code were done by Claude, an AI model by Anthropic; the book was written by Gemini, an AI model by Google. Two separate AI reviews attacked the proofs, and the note was repaired after them. No human expert has reviewed it yet.
