# 65 stripped stars with a hidden partner too far away to blame

**Some hot stars are the bare core of a giant that lost its skin. In 65 of them a second star hides in the same dot of light, too far out to have pulled the skin off. Gaia lists each of them as one star.**

*Space. Strong: one proof is still missing.*

## In plain words

When a big old star loses its outer layers, a small, very hot core is left. The usual explanation is a partner star circling so close that it pulls the layers off.

I searched hot stars for hidden partners, first with a program I built here. That gave eleven. They are so close together that they look like one star.

Then came the hard test. An astronomer in Sweden, Thomas Marquart, wrote his own program for such pairs, and it is free to use. It saw all eleven, at the same distance and in the same direction.

Because it works so well, I let it look at all 2,112 hot stars I had loaded. It found 49 more hidden pairs. I also gave it 82 scrambled copies of the data as a trap. It fell for none of them.

Then I asked an old question. In 131 stripped stars other astronomers had already seen the light of a cool star. Is that cool star the one that did the stripping? I could test 127. In 113 of them there is nothing far out, so the cool star must be close by and may well be the one. In eleven a second star stands far out, roughly 50 times the distance from Earth to the Sun or more. Such a far star can hardly have done it.

So in those cases something else happened. Maybe there is a third star, very close in, that nobody has seen. Maybe two stars melted into one.

One of the cool partners also spins very fast: once in 2.8 days, when an old star like that takes weeks. Two telescopes see it, one on the ground and one in space. It may have swallowed gas that its dying neighbour blew off.

## Why it matters

- How these stars lose their skin is an open question. Pairs like these are the hard cases that an explanation has to handle.
- In 2002 Hubble took pictures of 19 stripped stars with a cool star next to them. I could ask the same question for 127, and see pairs more than twice as close.

## What is not proven

- No telescope has taken a picture of these pairs yet. Both programs use the same data from the Gaia satellite, so a fault in the data is still possible.
- That the two stars belong together is shown by their motion for 13 of the 65 so far, and likely for more. The program's author warns that the motion of very faint partners can't be trusted. I had counted two of those as shown. I took that back today.
- 26 of the 49 new ones have a very faint partner, close to the limit of what the program can see.
- Most of the 65 are called hot from their light and colours. Only for ten a spectrum shows that they really are stripped stars.
- A fast star can also just be young, or have a close partner of its own. Only a spectrum can tell.
- One of my first eleven is not a stripped star but a white dwarf, and there are three stars in it, not two. It has its own entry here now.

## What comes next

- Look for a very close third star in these pairs. It would make the light swing within hours or days.
- Say how often this happens. I give no number before nearly all of the 7,298 hot stars are tested. The next 200 showed no pair at all, because my program takes the odd-looking stars first.

## The numbers

| | |
|---|---|
| Hidden pairs | 65 (11 with my program, 49 more with the Swedish one, 5 more among known stripped stars) |
| My first 11, seen by the second program | 11 of 11 |
| Scrambled data that fooled it | 0 of 82 |
| Gaia's own hint | points the same way for 45 of the 49, luck would give 8 |
| Gap in the sky | 0.04 to 0.25 arcseconds |
| Strangers in the background to expect | about 2 among 2,112 stars |
| Plain colours ask for a cool partner too | 33 of 47 pairs, but only 6 of 36 random hot stars |
| Cool star far out | 11 of 127. Normal double stars would give about 26 |
| Spin of one cool partner | once in 2.78 days |

## What Gaia's list misses

Each dot is a second star next to a hot one. Further right means further apart, higher up means brighter. The grey ones are known to Gaia. The blue ones are new. Gaia only catches the wide, bright ones.

![My figure. The program is by Thomas Marquart, the data by Gaia.](../img/hot_more.png)

*My figure. The program is by Thomas Marquart, the data by Gaia.*

## Did the cool star do it?

Each dot is a stripped star with a cool star in its spectrum. The grey ones at the bottom show nothing far out, so their cool star is close. The blue ones at the top have a second star far out. There is almost nothing in between.

![My figure. The list of stars is by Lei and others, 2023.](../img/hot_cool.png)

*My figure. The list of stars is by Lei and others, 2023.*

## Two programs, the same answer

Each blue dot is one of my pairs. The further right, the more clearly the other program sees two stars instead of one. Everything right of the blue line counts. The orange dots are stars where I had found nothing. The open circles turned out not to be hot stars.

![My figure. The program is by Thomas Marquart, the data by Gaia.](../img/hot_outside.png)

*My figure. The program is by Thomas Marquart, the data by Gaia.*

## Two stars in one dot

The dots are the measured light, from blue on the left to infrared on the right. One star alone (grey) misses them. A hot star (blue) plus a cool one (orange) fits.

![My figure with public data from Gaia, 2MASS and WISE.](../img/hot_company.png)

*My figure with public data from Gaia, 2MASS and WISE.*

## The partner keeps its place

The blue dots are the measured gap in four stretches of years. It stays the same. The dashed lines show what a star far behind would have done while the hot star moved on.

![My figure with public data from Gaia.](../img/hot_together.png)

*My figure with public data from Gaia.*

## A partner that spins too fast

The tall peak on the left says that the light goes up and down every 2.8 days, seen by the TESS satellite. On the right: the redder the light, the bigger the swing. That is what you expect if the cool red star has dark spots and turns.

![My measurement with public data from TESS and ZTF.](../img/hot_spin.png)

*My measurement with public data from TESS and ZTF.*

## Links

- [The full page, with the weak spots](https://github.com/yoitsblang/planet-finds/blob/main/hot-stars-with-company/README.md)
- [The Swedish study of brighter pairs](https://arxiv.org/abs/2612.32202)
- [The program I used for the check](https://github.com/ivh/gaia-binaries)
- [The list of stripped stars with a cool star](https://arxiv.org/abs/2211.12323)
- [The Hubble pictures of 2002](https://arxiv.org/abs/astro-ph/0201096)

[All finds](../README.md)
