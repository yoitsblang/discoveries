# The asteroid alarm uses a star map from 2015

**ATLAS watches the whole sky for asteroids heading our way. It measures them against stars where they stood in 2015, and the stars have moved since.**

*Space. Solid: two separate ways of checking agree.*

## In plain words

To say where an asteroid is, a telescope compares it with the stars around it. Stars look fixed, but each one drifts a tiny bit every year. A good star catalog lists that drift, so you can move every star to today's date before you use it.

ATLAS, the five-telescope network that watches for asteroids on their way to Earth, seems to leave that step out. The positions it reports are off by just as much as the stars have moved since mid 2015. The error grows every year. In pictures from October to December 2026 the stars are 11.3 years behind, and 11.3 years is just how long ago mid 2015 was.

The error is small: about the width of a human hair seen from 200 yards away. But it always points the same way in the same part of the sky, so taking more pictures doesn't make it go away.

The fix is easy. With one correction and nothing tuned by hand, the error to the north drops to about zero and the typical error of an asteroid over a year is cut roughly in half.

## Why it matters

- ATLAS made 64% of all measurements of the 2,105 asteroids I looked at in 2025 and 2026. Everyone who computes orbits uses them.
- Nobody corrects for it now, because ATLAS says it uses a modern star catalog, and those are treated as fine.
- It can be fixed for the future with a small change, and for all old measurements too.

## What is not proven

- I haven't seen the software of ATLAS. That the drift is left out is concluded from the positions they report.
- How much it matters for dangerous asteroids was not tested. Orbit programs give ATLAS a low weight, so for most of them it should be small.
- I found no earlier report of it. The same mistake was described for another telescope in 2012.

## What comes next

- One e-mail went to the ATLAS team on 23 December. Waiting for an answer.

## The numbers

| | |
|---|---|
| How old the star places are | 11.3 ± 0.4 years, in pictures from October to December 2026 (11.3 expected) |
| Compared with the Rubin telescope | Same asteroids, same nights, 800 of them: 10.0 ± 0.2 years in 2025 (10.05 expected) |
| Compared with NASA's orbits | 10.4 ± 0.7 and 11.1 ± 0.6 years for two of the telescopes |
| Average error to the north | 0.062 to 0.070 arcseconds before, under 0.005 after the correction |
| Typical error of an asteroid over a year | 0.093 to 0.100 arcseconds before, 0.030 to 0.051 after |
| Another telescope with the same fault | The Space Surveillance Telescope in Australia, with stars of about the year 2000 |

## The picture

Left: in parts of the sky where the stars drift more, ATLAS is off by more, right along the dashed line. The line is a prediction, not a fit. Rubin and Pan-STARRS stay flat. Right: the fault grows by one year every year.

![Blue is ATLAS, orange is Pan-STARRS, green is Rubin.](../img/atlas_stars.png)

*Blue is ATLAS, orange is Pan-STARRS, green is Rubin.*

## How it was found

I was getting ready to weigh asteroids and wanted to know how good each telescope is. So I computed the orbits of 2,000 asteroids from the Gaia satellite alone and compared every telescope with them. Rubin fit to a few thousandths of an arcsecond. ATLAS was off to the north, and more so every year.

I wrote down what the cause should look like before I tested it: the error must follow the drift of the stars, patch by patch, in both directions.

## A known case next door

Pan-STARRS in Hawaii shows the same fault while it used the first Gaia catalog, which has no drift for most stars. When it changed to the third one in 2023, the fault went away.

## Mistakes on the way

- My first map of star drift had too few stars in it, and the answer came out at half the size. With ten times more stars it fit.
- One of my programs crashed without a word on two asteroids that Rubin had just seen again this month. I found it and ran it again.

## Links

- [Full page with data, proof and the correction](https://github.com/yoitsblang/asteroid-finds/tree/main/atlas-star-motion)
- [What ATLAS is](https://atlas.fallingstar.com/)

[All finds](../README.md)
