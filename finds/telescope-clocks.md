# A famous sky survey sent in the wrong time for three years

**The ZTF telescope in California reported its asteroid positions about 15 seconds too early from 2017 to 2020. I found it by using the asteroids themselves as a clock.**

*Space. Solid: two separate ways of checking agree.*

## In plain words

When a telescope spots an asteroid, it writes down where it was and when. The "when" matters. If the clock is off, the asteroid looks like it's ahead of or behind where it should be.

I turned that around. I know where 34,000 asteroids should have been, so I could check the clocks of 211 telescopes against them, going back to 1993.

ZTF, one of the big sky surveys, stood out. Until December 2020 its times are about 15 seconds early. It takes 30-second pictures and reported the moment the shutter opened, when it should have been the middle.

They fixed it at the end of 2020. But the old measurements are still in the official archive with the wrong time, and I couldn't find a note that says so. Two other telescopes, in Australia and China, had wrong times this year or last.

## Why it matters

- Anyone who works out an asteroid's path from those records gets places that are off by roughly 100 miles in a usual case. That is small, but it always points the same way, so it does not average out.
- It's easy to fix: add 15 seconds.
- A telescope in Australia still seems to be 2 to 3 seconds early.

## What is not proven

- For the Australian and the Chinese telescope I don't know the cause.
- Errors under one second are too small for this method.
- ZTF's own team must have noticed, since they changed it. Their manual warns that the times inside their picture files are the start of the picture. It says nothing about the positions they sent in.
- Not checked by other scientists yet.

## What comes next

- The keepers of the records and the ZTF team have been told. Wait for an answer.
- Check whether the Australian telescope is still off next year.

## The numbers

| | |
|---|---|
| Telescopes checked | 211, over 23.2 million nights of measurements |
| ZTF, December 2017 to December 2020 | 15 to 18 seconds early, in all 35 months measured |
| ZTF, 2021 and 2022 | About 1 second early |
| ZTF times compared with its own image log | 820,085. Before the change 99.9% are the start of a picture, after it all are the middle |
| Asteroids near Earth against NASA's orbits | 15.5 ± 0.3 seconds early before the fix, 0.7 ± 1.0 after |
| Wrong ZTF positions in my sample | 2.0 million, of 33,268 asteroids |
| Australia (Space Surveillance Telescope), 2020 to 2026 | About 2 to 3 seconds early |
| China (Xinglong), December 2025 | 21 seconds early |
| Off by more than a second in some year | 40 of 211 telescopes |

## The picture

Each blue dot is one month. Zero means the clock is right. ZTF jumps from 15 seconds early to nearly right at the end of 2020. The orange diamonds are a separate test with asteroids near Earth.

![Gray: an ATLAS telescope in Hawaii with a good clock.](../img/telescope_clocks.png)

*Gray: an ATLAS telescope in Hawaii with a good clock.*

## How can an asteroid be a clock?

In 15 seconds a normal asteroid moves by a tiny amount, about the width of a quarter seen from 20 miles away. One measurement can't show that. But the shift always points along the asteroid's path, and fast ones shift more than slow ones. Over thousands of asteroids it adds up to a clear number.

## How I tried to break it

- I wrote down what near-Earth asteroids should show before looking. They showed it.
- East-west and north-south motion give the same seconds, though they have nothing to do with each other.
- ZTF's own image log, all 809,389 pictures: 466,299 times from before the change sit on the start of a picture (99.9%), 353,786 from after it sit 15.00 seconds later, in the middle (100%).
- Six other big telescopes come out near zero in the same test, as they should.

## Links

- [Full page with every telescope and year](https://github.com/yoitsblang/asteroid-finds/tree/main/telescope-clocks)

[All finds](../README.md)
