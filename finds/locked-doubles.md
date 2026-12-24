# Two asteroids that eclipse themselves

**(16941) and Lewispearce are listed as single rocks. But twice per turn, part of each one disappears behind the other part. They're doubles.**

*Space. Strong: one proof is still missing.*

## In plain words

Almost every asteroid is only a dot of light, even in big telescopes. So you can't just look and see if it is one rock or two.

As a pair turns, its dot of light wobbles a tiny bit. The Gaia telescope is good enough to see that. I checked 4,306 asteroids: whose light circles exactly once per turn, in step with the body? 43 stood out, where luck would give less than one.

But one lopsided rock can wobble too. So I made a test before looking. If there are two rocks, one must hide the other twice per turn when we see them from the side. The light has to drop, suddenly and deep.

A second space telescope, TESS, had both in view at the right time. (16941) dropped to about half its light twice per turn, 45 times out of 45. Lewispearce did it 25 times out of 25. When TESS saw them more from above, the drops were gone, as they should be.

Then I asked ZTF, a telescope in California. I worked out beforehand how much light should be missing each time it looked. For (16941) the answer came out at 1.02, where 1 is a perfect hit.

One question is left. The two halves could be apart, circling each other face to face. Or they could be touching, like a peanut. The numbers favour apart, but they don't rule out touching.

## Why it matters

- Pairs that always face each other are a special kind. The first one was only recognised in 2000.
- If the two rocks are apart, you can weigh them. That tells you whether they are solid or a loose pile of rubble.
- The Gaia team has hundreds of suspects like these. This shows a quick way to test them with pictures that already exist.

## What is not proven

- The Gaia team had both on its list of suspects first. New are the eclipses.
- Apart or touching is not settled. For (16941) the case for apart is strong, for Lewispearce it is weaker.
- The light alone could be copied by a single rock of just the right shape. But that shape fails on what Gaia measured, and on the pictures it hadn't seen.
- I found no earlier report of eclipses in either one, but I could have missed one.
- Sizes and distances are rough.
- Most of the 43 are probably just lopsided single rocks.
- Not checked by other scientists yet.

## What comes next

- Lewispearce can be seen from the side again from August 2027 to February 2028. A good amateur telescope can check it.
- (7065) is the best suspect still open. No telescope I have data from saw it from the side.
- The ZTF trick works for any asteroid with a known shape. I'm running it on 2,086 of them now.

## The numbers

| | |
|---|---|
| (16941), one turn | 25.344 hours |
| (16941), drops seen by TESS | 45 of 45, down to about half the light |
| (16941), missing light in ZTF | 1.02 of what was foretold, plus or minus 0.08 |
| (16941), the two parts, if apart | 35 to 50 km from centre to centre, the small one about 0.7 of the big one |
| Lewispearce, one turn | 23.474 hours |
| Lewispearce, drops seen by TESS | 25 of 25 (48 of 48 in the whole month) |
| Lewispearce, missing light in ZTF | 1.20 of what was foretold, plus or minus 0.16 |
| Known double that looks the same | (761) Brendelia |
| Ordinary asteroids that look like this | 0 of 23 |

## The drops

Dots are what TESS saw. Blue is the published shape, made as one rock. Red is two rocks. The drops start and end with a sharp corner, and the second one has a flat bottom: that is when the small one is completely hidden, or right in front.

![(16941), January and February 2020, all turns laid on top of each other.](../img/double_16941.png)

*(16941), January and February 2020, all turns laid on top of each other.*

## The second one

Lewispearce was seen from 7 degrees off. The drops are there, not quite as deep and with softer corners.

![(6916) Lewispearce, November 2022.](../img/double_6916.png)

*(6916) Lewispearce, November 2022.*

## The telescope in California

Red dots are the moments when we saw (16941) from the side. When the two parts line up, the light goes missing. Grey dots are from years when we saw it more from above, and nothing is missing.

![(16941) in ZTF, 2019 to 2026, against the published one-rock shape.](../img/double_ztf.png)

*(16941) in ZTF, 2019 to 2026, against the published one-rock shape.*

## Is the wobble real?

Three asteroids were photographed by space probes, so their true shape is known. It says exactly how far their light must wobble. Gaia measured 0.99 of that for Ida, 1.00 for Gaspra and 1.06 for Eros.

## How I tried to break it

- A separate AI program went at it three times with its own code. It gave one rock and two rocks the same free shape, and only added the hiding. For (16941) the misfit fell from 464 to 235, for Lewispearce from 361 to 272. Put at the wrong moments, the hiding gained at most 2.
- With Gaia's positions added, (16941) scores 192 as two rocks apart, 209 touching, 258 as one rock with a waist. Lower is better.
- I cut the measurements in halves, and into odd and even turns. The drops stay.
- (101890) was a suspect too. TESS saw no drops, so the test can say no.
- For an hour I believed it was proven that (16941) is two rocks apart. Then the checking program found a mistake in its own numbers, and I toned it down.

## Links

- [Full page with the list of 43, data and code](https://github.com/yoitsblang/asteroid-finds/tree/main/locked-doubles)
- [The Gaia team's list, December 2026](https://arxiv.org/abs/2612.04628)

[All finds](../README.md)
