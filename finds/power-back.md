# "Power back by 6 PM." Is it?

**At a big California power company the first time shown was right for 84% of customers. In small neighborhood outages it was 70%.**

*Safety. Solid: two separate ways of checking agree.*

## In plain words

When the lights go out, the power company's map names a time when they should be back.

I followed 123,763 outages in northern California from January 2021 to April 2022 and compared the first time shown with what happened.

84% of the customers had power again by then. If fewer than 100 homes were out, 70%.

Big outages come back section by section. With 1,000 or more out, 90% are back in time, but in about half of those outages someone is still waiting.

When the time gets moved, the warning comes late: the middle one came ten minutes before the old time ran out.

It depends on the company. Outages with five or more homes were over in time 65% of the time in northern California, 75% in Utah and its neighbors, and 80% in Nova Scotia.

## Why it matters

- People decide by that time: save the food, go to a hotel, buy batteries.
- The company says it is right more than 91% of the time. I can confirm that number, but its rule allows a second try: back by the automatic time, or within two hours of the first time a person sets afterwards.
- The last time shown is right for 96%. It gets moved until it fits.

## What is not proven

- The California test ends in 2022. The other two companies run to December 2026, but their maps give no outage numbers, so I had to match outages by start time and place.
- I see when the map stops counting a customer, not when a lamp goes on.
- Which times were set by a person is my reading of the data.
- My first count of customers was wrong (58%). A second, separate count caught it before anything was public.
- My own forecast was only a little better than a plain table (7 to 8%).
- I had expected the other two to look like California. Seven of my twelve guesses about them were wrong.

## What comes next

- More companies, wherever someone keeps old copies of the outage map.

## The numbers

| | |
|---|---|
| Outages followed | 123,763 |
| Customers back by the first time | 84% |
| With 2 to 99 homes out | 70% |
| By the company's own rule | 91% |
| Still dark at that time: back within 2 more hours | 50% |
| Within 8 more hours | 84% |
| Whole outages over within an hour of the time | 20% |
| Whole outages over in time (5 or more homes): California, Utah area, Nova Scotia | 65%, 75%, 80% |

## The picture

The same outages, each customer with the same weight, counted in three ways.

![Share of customers whose power was back in time. 123,632 unplanned outages in northern California.](../img/power_back.png)

*Share of customers whose power was back in time. 123,632 unplanned outages in northern California.*

## How it was tested

The company shows only the present. A programmer, Simon Willison, saved the map about every ten minutes for years. I read all 66,011 copies.

I practiced on 2019 and 2020, wrote down eight claims about whole outages, then opened 2021 and 2022 once. All eight held, one only just.

A second count, made without seeing my numbers, agreed on every number about whole outages and found the mistake in my count of customers.

## Links

- [The full page with every number](https://github.com/yoitsblang/official-forecasts-tested/blob/main/findings/31-power-back-by-six.md)
- [The saved copies of the map](https://github.com/simonw/pge-outages-pre-2024)

[All finds](../README.md)
