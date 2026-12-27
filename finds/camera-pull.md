# The sky camera that puts things in the wrong spot

**A big sky survey in California places faint new lights beside a galaxy's core when they are really in it, by up to half an arcsecond, depending on the corner of its camera.**

*Space. Solid: two separate ways of checking agree.*

## In plain words

ZTF is a telescope in California that photographs the whole northern sky every few nights and reports everything that changed.

If a new light sits exactly in the middle of a galaxy, a giant black hole may be swallowing a star. If it sits beside the middle, it is probably an ordinary exploding star. So the exact spot matters.

I took 3,291 quasars and 1,139 active galaxy cores. They flicker, but they cannot move. In ZTF's reports they do: since a change to the camera in October 2019 the spot is pulled east or west, and the camera's 64 quarters all behave differently. The worst one is off by half an arcsecond.

There is a second, slow effect. ZTF pins its pictures to a star map from 2015, but stars move. So its positions slide a little more every year.

The page has a map of the camera and a small program that shows how far off a report may be.

## Why it matters

- People throw out flares that seem to sit beside a galaxy's core. On the worst corners of the camera that can throw out a star torn apart by a black hole.
- With the map, anybody can correct for it.

## What is not proven

- The cause of the pull, a fault in how the camera is read out, was already found and described by others (Lacroix and others, 2025). New, as far as I know, is how far the public reports are off, corner by corner.
- I looked for torn stars that were missed because of it and found none so far.

## What comes next

- Correct older lists of off-centre flares with the map.

## The numbers

| | |
|---|---|
| Quasars and active cores used | 4,430 |
| Reports measured | about 300,000 |
| Worst corner of the camera | 0.53 arcseconds to the east |
| Corners that are fine (under 0.1) | 20 of 64 |
| Date it got bad | 23 October 2019 |
| Second check | by another AI model, with its own code: agrees; it corrected two details of the slow slide |

## The map of the camera

Each square is one of the 64 corners of the camera. Red and blue: how far a new light is pulled to one side or the other, before and after the change of October 2019.

![Data: ZTF through ALeRCE, ESA/Gaia/DPAC.](../img/pull_map.jpg)

*Data: ZTF through ALeRCE, ESA/Gaia/DPAC.*

## The slow slide

Quasars stand still, yet in the reports they slide a little every year, exactly against the average motion of the stars around them.

![Data: ZTF through ALeRCE, ESA/Gaia/DPAC.](../img/pull_drift.jpg)

*Data: ZTF through ALeRCE, ESA/Gaia/DPAC.*

## Links

- [The map, the numbers and the program](https://github.com/yoitsblang/missed-explosions/blob/main/position_pull/README.md)

[All finds](../README.md)
