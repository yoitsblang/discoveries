# Eleven stripped stars with a partner too far away to blame

**Some hot stars are the bare core of a giant that lost its skin. In eleven of them I found a second star hiding in the same dot of light, too far out to have pulled the skin off. A second, separate program sees all eleven.**

*Space. Strong: one proof is still missing.*

## In plain words

When a big old star loses its outer layers, a small, very hot core is left. The usual explanation is a partner star circling so close that it pulls the layers off.

I searched hot stars for hidden partners, with a program I built here. Eleven of them are really two lights. They are so close together that they look like one star. One of the eleven, PG 1536+097B, has been known as a stripped star for years, but the entry I found lists no partner.

For the four I worked out first, the real gaps are about 90 to 230 times the distance from the Earth to the Sun. From that far out, a partner can't strip a star by itself.

Then came the hard test. An astronomer in Sweden wrote his own program for such pairs, and it is free to use. I ran it on my pairs and on 20 stars where I had found nothing. It saw all of my pairs, at the same distance and in the same direction.

In six of the eleven the two stars belong together. The hot star moves across the sky, and the second one moves along with it. A star that just happens to stand behind it would have been left behind.

So something else happened. Maybe there is a third star, very close in, that nobody has seen. Maybe two stars melted into one.

One of the cool partners also spins very fast: once in 2.8 days, when an old star like that takes weeks. Two telescopes see it, one on the ground and one in space. It may have swallowed gas that its dying neighbour blew off.

## Why it matters

- How these stars lose their skin is an open question. Pairs like these are the hard cases that an explanation has to handle.
- The gap is less than a ten-thousandth of a degree. Hubble split only a few such stars, and not this close.

## What is not proven

- No telescope has taken a picture of these pairs yet. Both programs use the same data from the Gaia satellite, so a fault in the data is still possible.
- The other five move too slowly to show whether the partner travels along.
- Only one of the eleven is a known stripped star. For the others I read it from their light and colours.
- The check also found two weak spots of mine. My program misses very faint partners. And 755 stars on my list only looked hot because a brighter star next to them spoiled the measurement. They are out now, and none of the eleven is one of them.
- Three of the hot stars come out fainter than such stars usually are. That still needs an explanation.
- A fast star can also just be young, or have a close partner of its own. Only a spectrum can tell.

## What comes next

- Run the Swedish program over all hot stars I have. It sees fainter partners than mine.
- Then say how often this happens. I give no number before nearly all of the 7,298 stars are tested.

## The numbers

| | |
|---|---|
| Pairs | 11 (one is a known stripped star) |
| Seen by the second program | 11 of 11, limit fixed before |
| Gap in the sky | 0.09 to 0.14 arcseconds |
| Real gap | about 90 to 230 times Earth to Sun (first four) |
| Scrambled data as good | 0 of 1,500 tries, for each of the first four |
| Gaia's own hint | points the same way within 1 to 4 degrees (first four) |
| Travel together | shown for 6 of 11 |
| Test on a known pair | same gap and direction as Gaia's list |
| Spin of one cool partner | once in 2.78 days |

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

[All finds](../README.md)
