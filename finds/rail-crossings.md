# The government replaced a formula that worked

**A public tool says how many crashes to expect at every US rail crossing. Its formula from the 1980s was almost exactly right. The one that replaced it in 2020 is far off.**

*Safety. Solid: two separate ways of checking agree.*

## In plain words

The Federal Railroad Administration has a public tool that gives every rail crossing a number: how many crashes a year to expect. States and railroads use it when they pick crossings for gates and lights. In 2020 its old formula was replaced.

I checked both against what happened in the next years. At crossings with no crash in five years, the old formula expected 6,935 crashes, the new one 1,312, and 6,837 happened. Where there had been exactly one crash: old 1,960, new 3,651, happened 1,979. January to September 2026 shows the same: old 831, new 157, happened 813.

How did a worse formula pass its test? The agency compared both with crashes it had already fed into them. Copying the past would have scored 100%.

Two slips in the arithmetic explain it. It treats luck as if it were danger, so one crash or a clean record counts far too much. And it was made for five years of traffic, but the tool feeds it one day. Repaired, the new formula is slightly better than the old one.

A separate checker rebuilt it from the raw files, without knowing my result, and got the same.

## Why it matters

- The numbers are used where money for safer crossings is discussed. A quiet crossing with heavy traffic looks almost harmless there, and it is not.
- There is a fix that works today: the switch "Historical formula" in the tool.
- Both slips look easy to repair once someone checks the code.

## What is not proven

- How the slips got in. My copy gives the tool's own numbers, but I can't see its code. Only the Railroad Administration can say.
- The order of the crossings hardly suffers, and the agency itself says not to use the tool as a ranking.
- I tested whether repairing the slips would by itself pick better projects. That claim failed.
- The old formula runs too low at crossings with three crashes or more.
- I searched for an earlier note on this and found none. I may have missed it.
- No outside expert has checked it yet.

## What comes next

- Two lists for 2027 are locked. For 1,000 quiet crossings the tool expects 11 crashes and mine 120. For 1,000 crossings with one crash the tool expects 103 and mine 18.
- In 2026 mine ran too high on the quiet list: 90 expected by September, 67 happened. The tool expected 8.5.

## The numbers

| | |
|---|---|
| No crash in five years | Old formula 6,935, new 1,312, mine 6,542, happened 6,837 |
| Exactly one crash | Old 1,960, new 3,651, mine 1,983, happened 1,979 |
| The same in 2026, January to September | No crash before: old 831, new 157, happened 813. One crash: old 245, new 455, happened 270 |
| My copy of the tool | 260 of 264 published numbers in four states to within half a percent |
| The tool's own page | For Delaware, Ohio, Texas and California: new formula 270 crashes a year, old one 377. Shows 426 a year, 2021 to 2025 |
| 1,000 quiet crossings mine called worst, six years | New formula 68, mine 645, happened 639 |
| 1,000 one-crash crossings mine called safest | New formula 618, mine 103, happened 90 |
| Crashes in the test | 10,162, from 2020 to 2025 |
| Next year's crashes at the riskiest 1% | Mine finds 16% more (9 to 23%) |

## The picture

Crashes in the next year at US crossings, six years together.

![Green is the old formula, orange its replacement, black is what happened.](../img/rail_old_new.png)

*Green is the old formula, orange its replacement, black is what happened.*

## How the check was fooled

The report of 2020 says the new formula accounts for 62% of the crashes at crossings that had crashes, the old one for 30%. But those crashes were already an input of both.

I ran the same check against the next five years instead. There the old formula gives 101% of what happened, so almost exactly right. The new one gives 211%. Just copying the past scores a perfect 100% in the agency's check and 338% on the years that followed.

## Slip one: luck counted as danger

If a crossing has one crash in five years, is it dangerous or unlucky? The standard rule compares how much crossings really differ with how much is chance. The agency's report cites that rule, but counts chance as part of the real difference. So a crossing's own five years always get at least half of the say, even when they hold a single crash or none.

## Slip two: one day instead of five years

A formula like this must add up to about the crashes it was built on. With five years of traffic it gives 103% of them. With one day of traffic it gives 31%.

The tool uses the one-day version. With it, my copy gives 260 of 264 of the tool's own numbers in Delaware, Maryland, Ohio and Massachusetts. In my first version I called this "a factor of 365". That was the wrong label, and I corrected it.

## How it was tested

Every crossing record was put back to how it looked on each January 1, with only the crashes known by then. I fixed six claims after looking at 2012 to 2018, then opened 2020 to 2025 once.

## What went wrong

- Two of the six claims failed. I had promised 20% more crashes found at the riskiest 1%, it was 16%.
- I had also claimed that repairing the first slip alone clearly improves the order. It hardly does.
- I called my copy "as printed", but one equation in the report has a bracket in the wrong place and I had repaired it without saying so. The checker caught it.
- My copy of the old formula first missed its own entry check by 15%, and the test ran on anyway. The reason was a set of newer constants, which I then worked out from the tool's own numbers. The result holds with both sets.

## Links

- [The full page with every number](https://github.com/yoitsblang/official-forecasts-tested/blob/main/findings/18-rail-crossings.md)
- [The government's tool](https://safetydata.fra.dot.gov/gxaps-app/)
- [The agency's report from 2020](https://rosap.ntl.bts.gov/view/dot/53342/dot_53342_DS1.pdf)

[All finds](../README.md)
