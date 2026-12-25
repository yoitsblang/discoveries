# The official aftershock forecasts hold up. The archive makes them look wrong.

**After each sizeable US quake the government publishes the chance of more. The forecasts that were followed by a bigger quake get deleted. Put them back, and the chances fit.**

*Safety. Solid: two separate ways of checking agree.*

## In plain words

Since January 2025 a computer at the US Geological Survey publishes chances after each quake: how likely are more, and how likely is a bigger one? I compared them with what came.

In what a normal search of the archive shows, 9.2 equal or bigger quakes were expected within a week, and 3 came. It looks as if the government says three times too much.

It doesn't. When a bigger quake follows, the first forecast is withdrawn, so just those cases are missing. With 98 deleted forecasts put back, 13.2 were expected and 15 came.

One real flaw is left. After quakes that start 70 kilometers down or deeper, the chances are far too high: 9.9 expected with an aftershock within a month, one came. The same method on 433 deep quakes around the world says 51%, and 14% came.

I also tried to beat the government's numbers. On the first test I failed: 7% better, which could be luck.

Two separate checkers built both counts again from the raw files and got the same.

## Why it matters

- Anyone who tests or trains a model on this archive learns that bigger quakes hardly ever follow. That is the most dangerous thing to get wrong.
- The deleted ones can still be found with one extra word in the search. I wrote down how.
- For deep quakes, common in Alaska and the Mariana Islands, a starting value of their own cut the error by 42% in my test.

## What is not proven

- The equal or bigger quakes are only 15. The truth can lie between 0.6 and 1.7 times what the forecasts say.
- About half of the deletions have another reason: the quake turned out smaller than first thought.
- Withdrawing a forecast is on purpose, so that people see one forecast and not two. Nobody hides anything.
- That deep quakes have few aftershocks has been known for decades. New is only the check of the forecasts that were really issued.
- I searched for an earlier warning about the deleted forecasts and found none. I may have missed it.
- No outside expert has checked it yet.

## What comes next

- My own model is frozen and gets judged on all forecasts of 2027, deleted ones included. I give it 80% to beat the official chances. Scored in January 2028.

## The numbers

| | |
|---|---|
| A bigger or equal quake within a week, normal search | 9.2 expected, 3 came (224 quakes) |
| With the deleted forecasts | 13.2 expected, 15 came (322 quakes) |
| Forecasts followed by one within a month | 15, of which 12 are deleted |
| Shallow quakes, forecast after 6 hours | 60 expected with an aftershock within a month, 64 came |
| Deep US quakes, first forecast | 9.9 expected, 1 came (34 quakes) |
| Deep quakes around the world, size 6 and up | 51% said, 14% came (433 quakes) |
| My model, first test | 7.3% less error, range -0.3 to 15.1: not proven |
| The separate checks | 9.1 and 3, 13.1 and 15; deep 3.7 times too high, same as mine |

## The hole in the archive

Left: equal or bigger quakes within a week. Right: quakes that had an aftershock, by how old the forecast was.

![Gray is what the forecasts said, green what came.](../img/aftershock_record.png)

*Gray is what the forecasts said, green what came.*

## Cases a normal search does not show

- Brawley, California, May 10, 2026: size 4.5, 12% for an equal or bigger one within a month. A 4.7 came three and a half hours later.
- South of Adak, Alaska, March 19, 2025: size 5.0, 7%. A 5.6 came 20 hours later.
- South of Nikolski, Alaska, September 3, 2026: size 5.3, 7%. A 5.4 came an hour and a half later.
- A chance of 7% that comes true is not a mistake. About 7 in 100 should.

## Deep quakes

Left: quakes outside the US by depth. Right: the US forecasts for deep quakes.

![Gray is what the method says, green what came.](../img/deep_aftershocks.png)

*Gray is what the method says, green what came.*

## Two deep ones

- West of Nikolski, Alaska, September 17, 2026: size 6.4, 115 kilometers down. The first forecast said 91% for an aftershock of size 4 or more within a month. None came.
- Near Unalaska, Alaska, January 26, 2025: size 5.6, first put at 72 kilometers. 59%, and one came. The official number was right.

## What went wrong

- My model was 22% better in the practice years and only 7% on the real forecasts. Looking for the reason, I found the hole: I had been scoring a record with cases taken out.
- On the complete record it is 15% better. That was a second look, so I don't count it.
- I first blamed every deletion on a bigger quake. The separate checker showed that about half were quakes that had turned out too small.

## If you feel a quake

Drop, cover and hold on. A low chance is not safety. After about 1 in 20 of these quakes an equal or bigger one came within a month, and nobody can say after which.

## Links

- [The full page with every number](https://github.com/yoitsblang/official-forecasts-tested/blob/main/findings/24-aftershock-forecasts.md)
- [How the government explains its forecasts](https://earthquake.usgs.gov/data/oaf/overview.php)
- [The program that deletes them](https://github.com/opensha/opensha-oaf/blob/master/src/main/java/org/opensha/oaf/aafs/ExGenerateForecast.java)

[All finds](../README.md)
