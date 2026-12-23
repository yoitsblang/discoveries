# 533 gene records read in the wrong language

**Public databases translate the DNA of some yeasts with the wrong code table. One is a dangerous hospital fungus.**

*Life. Solid: two separate ways of checking agree.*

## In plain words

DNA is a recipe for proteins, written in three-letter words. Almost all life uses the same dictionary, but the tiny power plants inside cells (mitochondria) sometimes use a slightly different one.

When a record is filed, somebody picks the dictionary. For 533 yeast records the wrong one was picked, so about 1 in 12 building blocks of their listed proteins is wrong. The error was copied into other databases, and even into computer-made 3D models.

Real protein measurements from one of these yeasts, Candida auris, back this up: 14 of 14 test pieces read the way I say.

## Why it matters

- People design drugs and tests from these sequences. Candida auris is a hard-to-treat hospital infection.
- The fix is ready to use: the list and the corrected proteins are public.

## What is not proven

- Specialists already knew that these species use the other dictionary. What is new is the list, the size of the error, the corrected sequences and the protein test.
- I have not found a study that reached a wrong conclusion because of it.

## What comes next

- Waiting for UniProt and NCBI to answer the reports.

## The numbers

| | |
|---|---|
| Records | 533: 474 GenBank, 59 RefSeq |
| Proteins with errors | 3,378 of 3,434, about 8.6% of their building blocks |
| Copied into | 355 UniProt entries, 309 of them with an AlphaFold model |
| Protein test, Candida auris | 14 of 14 pieces agree |
| Same test, baker's yeast | 10 of 11 pieces, where the usual table is right |
| Already fixed by GenBank | 7 genomes; my corrected proteins match theirs in 98 of 98 cases |

## The evidence

The word ATA means isoleucine in one table and methionine in the other. In real C. auris proteins it is isoleucine or leucine every time it was measured, where the record says methionine. (The method can't tell those two apart.) A second affected yeast, Pichia kudriavzevii, gave only weak support: 3 of 5.

The genes themselves, NCBI's own species list and a published 2023 survey point the same way.

## Links

- [Full page, lists and corrected proteins](https://github.com/yoitsblang/genome-hunt)

[All finds](../README.md)
