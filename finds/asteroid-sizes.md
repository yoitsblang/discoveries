# Slow asteroids are listed too big

**I built a ruler out of light to measure asteroids. It shows that slowly spinning ones are listed about 10% too big in some of the lists everybody uses.**

*Space. Strong: one proof is still missing.*

## In plain words

Even the biggest telescopes see most asteroids as a dot. So their sizes mostly come from heat: a warm rock that glows this much must be this big.

There's another way. The sunny side of an asteroid is brighter than the rest, so its light sits a tiny bit off its middle. The bigger the rock, the bigger that offset. The Gaia telescope is so exact that I could use the offset as a ruler.

The ruler agrees with the lists to about 10%. Then I looked at asteroids that turn slowly. The Sun bakes one side for longer, so that side gets hotter than the usual heat rule expects, and the rock looks bigger than it is.

That is what came out. In lists where the heat rule was fixed, slow spinners are about 10% too big. That's about a third too much volume. In lists where the rule was fitted, they're about right.

I also left Gaia out completely and compared the published lists with each other. Same answer.

On New Year's Eve I tested it again in a separate way: with the width of Gaia's images instead of the position of the light. Same answer, about 10%.

## Why it matters

- Size goes into everything else: how heavy an asteroid is, how dense, how dark, how hard it would hit.
- It's easy to avoid: for slow spinners, use the lists where the heat rule was fitted.
- The ruler needs no heat camera. It works from positions alone.

## What is not proven

- The first version said 11 to 15%. It used Gaia's own spin periods, and many of the long ones are wrong. With better periods it's about 10%.
- The idea that slow spinners look too hot is old. New is the independent check and how big the error is.
- The ruler itself is only good to about 10%, and it is meant for groups. For one asteroid it's rough.
- Most asteroids show about 10% less offset than a smooth ball should. I can't explain that yet.
- One of my predictions failed: round asteroids should hardly care which way they are tilted, but they do.
- Not checked by other scientists yet.

## What comes next

- Find out where the missing 10% goes.

## The numbers

| | |
|---|---|
| Slow spinners, lists with a fixed heat rule | 15% too big by the Gaia ruler, 11% by comparing the lists |
| Same, if the rule was fitted | 4% by the Gaia ruler |
| Asteroids compared | 697 slow, 1,444 normal |
| "Slow" means | One turn takes more than 50 hours |
| Main-belt asteroids over 20 km whose light leans to the Sun | 99.4% of 2,005 |
| Asteroids with a size from light | 3,822 |

## The picture

Blue: what the Gaia ruler says. Orange: what you get by comparing the published lists, without Gaia. The two lists at the bottom are the ones where the heat rule was fitted.

![WISE, AKARI and IRAS are space telescopes that measure heat.](../img/slow_spinners.png)

*WISE, AKARI and IRAS are space telescopes that measure heat.*

## How I tried to break it

- I wrote down beforehand which lists should show it and which should not.
- A second AI program got the job of tearing it apart, with its own code. It found two serious mistakes in my first draft, and they are fixed. The result on slow spinners held up.
- That same program had the idea to leave Gaia out and compare the lists.
- Without the asteroids that seem to have a moon, nothing changes.

## The blackest asteroids

Asteroids listed as extremely dark are, as a group, listed too big as well. Much of that is a sorting effect: pick the darkest and you pick the ones measured too big. But under 3% there is more to it than that.

## Links

- [Full page with data, tests and mistakes](https://github.com/yoitsblang/asteroid-finds/tree/main/asteroid-sizes)

[All finds](../README.md)
