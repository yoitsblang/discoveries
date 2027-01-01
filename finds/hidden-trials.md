# Over 2,000 open medical trials that a search near home can't see

**The US government's trial list puts hospitals in Rome, Milan, Munich and other cities in the wrong place. People looking near home miss trials that are open right now.**

*Safety. Solid: two separate ways of checking agree.*

## In plain words

ClinicalTrials.gov is the big public list of medical trials. Sick people use it to find a trial close to home.

Each hospital on it has a point on a map. Hospitals listed under "Roma" got a point 363 km (225 miles) away from Rome. The same happened to many in Milan, Munich, Turin, Genoa, Padua and Frankfurt.

Others have no point at all. Sometimes somebody typed the city wrong. One leukemia trial in Houston is filed under "Huston", so a search for Houston misses it. Many hospitals in Japan have no point either.

I asked the list's own search for each of these trials, from the hospital's own postal code. 2,069 open trials didn't come up. At least 519 of them are for cancer.

There's a trick that works today: leave the location empty and type "Roma OR Rome" in the "Other terms" box. For lung cancer in Rome, that finds all 94 open trials. The normal search found 27 of them.

## Why it matters

- A trial can be someone's best option, and you can't ask about one you never see.
- It can be fixed in one place: the list of cities behind the map.
- Until then, the trick with both names gets around it.

## What is not proven

- I don't know the cause. The registry says it changed its city database in August 2025, and that would fit.
- About half the hospitals outside the US couldn't be checked, so the real number is probably higher.
- I don't know if anyone really missed a trial because of it.
- Nobody outside has checked this yet.

## What comes next

- See if the registry fixes it, and count again.

## The numbers

| | |
|---|---|
| Open trials hidden | 2,069 |
| With a wrong point, outside the US | 1,376 |
| With no point, outside the US | 898 |
| In the US | 101 |
| Of the wrong-point trials, for cancer | 519 |
| Hospitals with a good point that came up in the same test | 400 of 400 |
| Trials looked at | 65,584 |

## The picture

Blue is the real city. The orange cross is where the registry puts it.

![Number of open trials that a 50 km search around the hospital misses.](../img/hidden_trials.png)

*Number of open trials that a 50 km search around the hospital misses.*

## How it was tested

I took every open trial on the list and compared each hospital's map point with its own postal code.

Then I asked the list's own search for the trial within 50 km of that postal code (50 miles in the US). Only the ones that stayed away are counted.

I read 80 of the hidden ones outside the US by hand, picked at random, and all the US ones. One US entry wasn't a place, so I left it out.

The groups overlap a little: one trial can have a wrong point in Italy and no point in Japan. That's why they add up to more than 2,069.

## Links

- [The full page with the list](https://github.com/yoitsblang/hidden-trials)
- [ClinicalTrials.gov](https://clinicaltrials.gov)

[All finds](../README.md)
