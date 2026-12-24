# Seven asteroids that are really pairs

**Henyey, Goffin, Magni and four more are in every catalog as single rocks. Each one looks like two, circling face to face and hiding each other twice per turn.**

*Space. Strong: one proof is still missing.*

## In plain words

Almost every asteroid is only a dot of light, even in big telescopes. So you can't just look and see if it is one rock or two.

But if there are two, and you look from the side, one hides the other twice per turn. The light drops suddenly and deep. A single rock can only fade slowly.

ZTF, a telescope in California, photographs the sky every few nights. I took slowly turning asteroids whose shape is known and asked: is light missing at exactly the moments when a second rock would hide? For most the answer is no. A handful stood out.

Then I looked them up in TESS, a space telescope that had watched some of them for weeks. Henyey, listed as one rock since 1928, falls to about 40% of its light twice per turn. 45 drops were due, 45 came. When TESS saw it from another angle, the drops were gone, as they should be.

Goffin is the prettiest. Each of its drops has two dips. In one, a rock passes in front of the other. In the other, its shadow falls on it. The gap between them has to match the angle between the Sun and the telescope. In December 2021 that angle was 20 degrees and the gap 19.5. A month earlier it was 17 and the gap 16. A year earlier it was about 0, and there was only one dip.

## Why it matters

- Pairs that always face each other are rare finds. They tell how rocks in space split up and settle down.
- With a pair you can weigh both rocks, from nothing but light.
- The method needs no new telescope. It works on pictures that already exist, for thousands of asteroids.

## What is not proven

- How sure: Henyey and Goffin very strong, Magni and (9557) strong, Cezanne, (49938) and (66770) probable.
- A thin bridge between the two rocks, like a barbell, can't be ruled out from light alone. No asteroid like that is known. For Cezanne even a thicker neck would fit.
- Nobody has seen the two rocks as two dots yet.
- Distances are right to 20 or 30%, densities to about a factor of two. I tested that on two pairs that were known before.
- Six more hide a part of themselves, but they could also be one body shaped like a peanut: (16941), Lewispearce, (41460), (51263), (24513) and the Jupiter Trojan Erichthonios.
- I found no earlier report for any of the seven, but I could have missed one.
- Not checked by other scientists yet.

## What comes next

- Cezanne can be seen from the side right now, until the end of January 2027. I wrote down 68 drops before they happen, and the ZTF pictures of the next weeks will grade me.
- 7,244 more asteroids are being tested.
- Goffin is next seen from the side from December 2029, Henyey in spring 2032. Both are bright enough for good amateur telescopes.

## The numbers

| | |
|---|---|
| Asteroids tested so far | 1,581 |
| Henyey, one turn | 31.5 hours |
| Henyey, how badly each picture fits | one rock 3,027, touching 1,884, two rocks 952. Perfect: about 957 |
| Goffin, one turn | 29.1 hours |
| Goffin, gap between hiding and shadow | 19.5 degrees, give or take 1. Foretold: 20 |
| Magni, one turn | 22.4 hours |
| Magni, how badly each picture fits | one rock 1,315, touching 936, two rocks 786. Perfect: about 786 |
| (9557), one turn | 53.6 hours |
| (9557), how badly each picture fits | one rock 764, touching 619, two rocks 392. Perfect: about 614 |
| Cezanne, how badly each picture fits | one rock 1,122, touching 734, two rocks 505. Perfect: about 535 |
| (49938), how badly each picture fits | one rock 944, touching 568, two rocks 460. Perfect: about 589 |
| (66770), how badly each picture fits | one rock 651, touching 700, two rocks 530. Perfect: about 579 |

## Goffin's double dips

On the left one full turn, seen by TESS in December 2021. In the middle and on the right the two drops, close up. The red lines are not fitted. They stand where the angle between Sun and telescope says they must.

![(1722) Goffin: a rock passes, then its shadow.](../img/double_goffin.png)

*(1722) Goffin: a rock passes, then its shadow.*

## Henyey from two sides

Dots are what TESS saw. Red is two rocks. Blue is the best that any single rounded rock can do. On top we look from the side, below from 25 degrees off. The same asteroid, but the drops are gone.

![(1365) Henyey in autumn 2023 and spring 2025, all turns laid on top of each other.](../img/double_1365.png)

*(1365) Henyey in autumn 2023 and spring 2025, all turns laid on top of each other.*

## Cezanne, Magni and (49938)

Cezanne's two rocks are not equal. One drop is deep and pointed, the other has a flat bottom: that is when the small one is completely hidden, or right in front. From that I worked out how much its light should wobble: 39% of its radius. The Gaia telescope had measured 45%, plus or minus 9.

![Cezanne in April 2025, Magni in February 2021, (49938) in summer 2023.](../img/double_pairs.png)

*Cezanne in April 2025, Magni in February 2021, (49938) in summer 2023.*

## A third telescope as the judge

I froze my picture of each pair and asked it how bright the asteroid should have been each time Gaia looked, years earlier, from 2014 to 2020. Red dots are moments when light should be missing. On the line means exactly as foretold. For Cezanne, Magni and (49938) it was right there. Henyey had only three such moments: two hits, one miss.

![Foretold loss of light against the loss that Gaia measured.](../img/double_gaia.png)

*Foretold loss of light against the loss that Gaia measured.*

## How I tried to break it

- One rock and two rocks get exactly the same free shape. Only the hiding is added. If I put the hiding at wrong moments, it gains nothing.
- Could a lumpy rock fake it? I put real ones, Eros and Ida, photographed by spacecraft, and three made-up peanuts in the place of the pairs. None did.
- A separate AI program started again from the raw pictures, with its own code and the order to kill the claims. Henyey and Goffin hold, it says, very strong. Magni, Cezanne and (49938) it calls probable. It didn't check (9557) and (66770).
- Known pairs came out by themselves: 5 of 8. For two of them I compared the density with the published one. It fits, but only roughly.
- Six that looked promising did not hold up, and I dropped them.
- The first two I published last night, (16941) and Lewispearce, stay in the weaker group.

## Links

- [Full page with data, code and every mistake](https://github.com/yoitsblang/asteroid-finds/tree/main/locked-doubles)
- [The shape archive I used](https://damit.cuni.cz/projects/damit/)

[All finds](../README.md)
