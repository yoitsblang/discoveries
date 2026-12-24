# Asteroids that seem to have a hidden moon

**40 asteroids wobble in a neat little circle, the way they would if a moon was pulling on them. 21 of them are on no list I could find.**

*Space. Strong: one proof is still missing.*

## In plain words

Some asteroids have a small moon. Most are far too small and far away to see it. But when two rocks circle each other, the dot of light we see swings back and forth by a few miles.

The Gaia space telescope measured positions so exactly, for five and a half years, that this tiny swing shows. The Gaia team looked for it in stretches of a few days. I used all the years at once.

For 40 asteroids one simple circle explains the wobble. 6 already have a known moon, which is a good sign. 13 were suspects on the Gaia team's lists, and now have a sharper orbit. 21 are new, as far as I could find.

Then I checked with a second space telescope, TESS. If we see an orbit from the side, one rock covers the other and the light dips. For (6364) the dips are there: about 9%, at every half orbit. TESS alone gives 2.306 days. Gaia gives 2.304. Two telescopes, two different methods, the same answer.

## Why it matters

- Moons tell you what an asteroid weighs, and with that whether it is solid rock or a pile of rubble.
- Each one comes with its rhythm, and most with dates in 2027 and 2028 when the moon should pass in front. Anyone with a good amateur telescope can prove it or sink it.
- The orbits are good to about 1 part in 10,000.

## What is not proven

- For a single asteroid this is strong evidence, not proof.
- Only orbits under 10 days are checked. 38 more with longer ones are kept apart, because I don't trust them yet.
- For (19235) a dip should have shown up in TESS, and it didn't. That one is doubtful now.
- (14379) is doubtful too: Gaia should have seen it dim, and it didn't.
- Gaia's own brightness shows the dimming for all orbits together, but the known doubles carry that. For the new ones alone it is too weak to count.
- A few may be one lopsided rock instead of two.
- I can't say how big the moons are.
- Not checked by other scientists yet.

## What comes next

- Tell the people who hunt asteroid moons where and when to look.
- Find out what makes the long, slow wobbles.

## The numbers

| | |
|---|---|
| Asteroids with a clear orbit | 40 (6 known doubles, 13 earlier suspects, 21 on no list) |
| Known doubles where I got the published period | 9 of 10 |
| Best control, (4350) Shibecha | 1.04128 days here, 1.0413 published |
| (6364), Gaia against TESS | 2.304 and 2.306 days |
| Chance that shuffled data does as well for (6364) | None of 12,000 tries |
| How fast (6364) itself spins | 2.73 hours, or 5.46 if its light has two humps per turn |
| Best date to check (6364) | July to October 2028 |

## What a moon looks like

This is (4350) Shibecha, a known double. I found its orbit from Gaia's positions alone. The orange lines are the moments when one rock should cover the other, the shaded parts how unsure that is. TESS sees both dips, a bit late but within the error.

![Brightness of Shibecha over one orbit, measured by TESS.](../img/moon_shibecha.png)

*Brightness of Shibecha over one orbit, measured by TESS.*

## The new one: (6364)

Much fainter, so the points scatter. This is the average of 20 crossings in two cameras. The Gaia team had it as a suspect, with nearly the same period.

![Two dips, half an orbit apart, near the predicted moments.](../img/moon_6364.png)

*Two dips, half an orbit apart, near the predicted moments.*

## How I tried to break it

- I shuffled the measurements 366 times. Not one clear orbit came out.
- I hid a fifth of the measurements, five times over. The orbits had to come back and foretell the hidden ones.
- A second AI program got three rounds to tear it apart with its own code. The core held. It killed several of my claims on the way: sizes of the moons, dips in another asteroid that were really a passing star, and a chance I had worked out wrong.
- My first blind test failed by my own rule: 7 of 13 periods agreed, and I had asked for 70%. For the other 6 the known moon is too close in to cause the wobble.

## The odd one

(2786) Grinevia dimmed five times in February 2022, on a beat of 6.32 days. Gaia says 6.30. But the dips come in two sets that don't fit a round orbit. It's probably a double. I don't understand its orbit yet.

## Links

- [Full page with all 40, data and dates](https://github.com/yoitsblang/asteroid-finds/tree/main/hidden-moons)
- [The Gaia team's search from 2026](https://arxiv.org/abs/2605.22702)

[All finds](../README.md)
