# A weather forecast for stars

**Which white dwarfs will flare up in the next 30 days? 1,112 stars, each with a chance, written down before it happens.**

*Space. Strong: one proof is still missing.*

## In plain words

Some white dwarfs flare up every few weeks. Usually you learn about it when it is already running.

So I made a forecast, like for rain: for each star a chance for the next 14 and 30 days. It is about 28 December 2026 to 27 January 2027 and was fixed before.

A second AI found mistakes in my first version. The worst: the telescope gives some stars two numbers, and I had taken them for two stars. So I made a corrected one, also in time. Both stay public and both will be scored.

Played through the past, the chances are honest: of the cases with "45 %" about 44 % happened. But it is only a little better than knowing how often each star flares. These stars are moody.

## Why it matters

- To catch the first hours of an outburst, you have to watch the right star before it starts.
- A forecast that is fixed before can fail. That is the point.

## What is not proven

- The gain is small: the error is 6.5 % smaller than with the average rate alone for 14 days, 4.2 % for 30 days.
- In the last two months of the test fewer stars flared than forecast.
- One month is too short to decide. Six issues will.

## What comes next

- The next issue at the end of January.
- The score: possible from about 30 March 2027.

## The numbers

| | |
|---|---|
| Stars | 1,112 |
| Expected within 14 days | 249 |
| Expected within 30 days | 409 |
| Test on the past | 47 dates for 14 days, better than the average rate at 43 of 43 with enough stars |
| X Leo, 30 days | 86 % |
| CN Ori, 30 days | 77 % |
| Window | 28 December 2026 to 27 January 2027 |

## The test on the past

The finished recipe, played through every month since August 2022, only with what was known on that day.

![Left: what was said against what happened. Right: how much smaller the error is.](../img/star_forecast.png)

*Left: what was said against what happened. Right: how much smaller the error is.*

## What was wrong in the first version

- One star, two numbers: 21.6 % of the test cases had the same star in the training part.
- The brightness limit had been computed with later data.
- The highest 14-day chances had been cut after looking.
- Five quasars, one galaxy core and one young star were on the list.
- I gave dates for three stars. They were no better than random dates, so they are gone.

## Links

- [The corrected forecast](https://github.com/yoitsblang/missed-explosions/blob/main/outburst_forecast/ISSUE_1b.md)
- [The corrections](https://github.com/yoitsblang/missed-explosions/blob/main/outburst_forecast/CORRECTIONS.md)

[All finds](../README.md)
