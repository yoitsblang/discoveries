# Half the genome of the bone bacterium, and what it turned out to be

**We rebuilt 6.14 million letters of the bacterium that lives in old bones. It is not a new species, and nothing in it says it eats bone.**

*Life. Solid: two separate ways of checking agree.*

## In plain words

Last time we had about 3,700 letters of this bacterium, taken from the DNA record of an extinct duck. That is too little to say what it is.

So we went to a 1,600-year-old horse bone from Hungary whose DNA is public, took one piece of the bacterium as a seed, and kept every other piece of that sample that rises and falls together with it across 91 other old skeletons. Pieces of the same organism go up and down together; pieces of a different one do not.

That gave 6.14 million letters, about half a bacterial genome, carrying 53 percent of the 36 house-keeping genes that every bacterium has exactly once, and none of them twice. Twice would mean we had glued two organisms together.

Then we asked what it is. Against 27 named species of its family it is 80 to 90 percent the same. Against one cultured strain that somebody deposited without a name, Streptosporangium sp. NPDC006007, it is 97.5 percent the same. That is inside one species. So it is not new. Somebody has already grown it in a dish, they just did not know it lives in bones.

Last, we counted its collagen-cutting genes, the tools you would need to eat bone. It has 0.33 per million letters. Its relatives, which live in soil, have 0.24 to 2.03. It is at the bottom. There is no sign it is built for bone.

## Why it matters

- A name is the difference between a curiosity and something anyone can order, grow and test. This one can be ordered.
- The negative answer is the useful one: the bacterium that is everywhere in old bone is not a bone-eating specialist, so whatever destroys buried bone is probably something else.

## What is not proven

- It is half a genome, not a whole one. The other half is still missing.
- The 97.5 percent is measured in 495 anchored windows, not as a proper whole-genome comparison.
- Gene counts are not activity. It could still eat bone with tools we did not count.
- No outside expert has checked this yet.

## What comes next

- Find a deeper bone sample and fill in the other half.
- Run a proper whole-genome comparison with the cultured strain.
- Someone with the strain in a dish could simply test it on bone.

## The numbers

| | |
|---|---|
| Letters rebuilt | 6,140,000 in 1,386 pieces |
| House-keeping genes found | 19 of 36 (53 percent), none twice |
| Old skeletons that carry it | 21 of 57 at half its pieces or more |
| Same organism across digs | 99.7 percent (horse bone against British dental plaque) |
| Closest named species | 80.3 to 89.9 percent |
| Closest cultured strain | 97.5 percent (NPDC006007) |
| Collagen-cutting genes | 0.33 per million letters; relatives 0.24 to 2.03 |

## How we knew the recipe was not fooling us

Two controls, both decided before the run. First we fed it a horse mitochondrion as the seed: it returned horse and nothing else. Then we fed it 20 random seeds from an unrelated assembly. Our first recipe built bins over 4 million letters out of 5 of those 20 random seeds, which means it was building genomes out of nothing. We threw that recipe away, normalised each sample by its own depth, and ran everything again. After that no random seed produced anything the size of a genome.

## The measuring bug that nearly cost us the answer

Our first DNA comparison read 36 to 49 percent for sequences we knew were about 95 percent the same. It stopped at the first missing letter and could not see matches on the reverse strand. We replaced it with a proper alignment anchored on an exact 18-letter match. Then the numbers agreed with what the genes said. The whole conclusion turns on that fix.

## And a counting bug

The first count of collagen-cutting genes said 811 copies in 6.58 million letters, which is absurd. It was counting query-and-piece pairs instead of distinct places in the genome. Counted properly it is two.

## Links

- [The full page, data and code](https://github.com/yoitsblang/genome-hunt/blob/main/bone_genome/README.md)
- [The earlier find it grew out of](https://github.com/yoitsblang/genome-hunt/blob/main/bone_dweller/README.md)
- [Logan, the ready-made assemblies we used](https://doi.org/10.1101/2024.07.30.605881)

[All finds](../README.md)
