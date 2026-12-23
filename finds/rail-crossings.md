# The government's rail-crossing numbers are off

**A public safety tool says how many crashes to expect at every rail crossing in America. Two slips in its arithmetic make it far too calm about most of them.**

*Safety. Strong: one proof is still missing.*

## In plain words

The Federal Railroad Administration has a public tool that gives every rail crossing a number: how many crashes a year to expect. States and railroads use it when they pick crossings for gates and lights.

I checked it against what happened. Where a crossing had been quiet for five years, the tool expects only a fifth of the crashes that then come. Two thirds of all crashes happen at those crossings. Where there had been exactly one crash, it expects almost twice too many.

Then I looked for the reason and found two slips. It treats luck as if it were danger, so one crash or a clean record counts far too much. And it behaves as if the traffic were divided by 365, like a mix-up of days and years. With both slips built in, my copy gives the same numbers as the live tool, 4% off at worst, on 158 crossings.

A separate checker rebuilt it all from the raw files and got the same.

## Why it matters

- The numbers are used to decide which crossings get safer. A quiet crossing with heavy traffic looks almost harmless there, and it is not.
- Both slips look easy to repair once someone checks the code.

## What is not proven

- Why the slips are there. I can't see the tool's code. Only the Railroad Administration can say.
- The order of the crossings is much less wrong than the numbers, and the agency itself says not to use the tool as a ranking.
- I know of no single decision that went wrong because of it.
- I searched for an earlier note on these slips and found none. I may have missed it.

## What comes next

- Two lists for 2027 are locked. For 1,000 quiet crossings the tool expects 11 crashes and mine 120. For 1,000 crossings with one crash the tool expects 103 and mine 18.
- In 2026 mine ran too high on the quiet list: 90 expected by September, 67 happened. The tool expected 8.5.

## The numbers

| | |
|---|---|
| The tool's own page | Expects 270 crashes a year in Delaware, Ohio, Texas and California. Shows 426 a year, 2021 to 2025 |
| No crash in five years | The tool expects 0.19 of what happens, mine 0.96 |
| One crash in five years | The tool 1.84, mine 1.00 |
| 1,000 quiet crossings mine called worst, six years | Tool 68, mine 645, happened 639 |
| 1,000 one-crash crossings mine called safest | Tool 618, mine 103, happened 90 |
| Crashes in the test | 10,162, from 2020 to 2025 |
| Next year's crashes at the riskiest 1% | Mine finds 16% more (9 to 23%) |

## The picture

Left: crashes expected against crashes that happened, 1 is right. Right: two lists of 1,000 crossings made each January.

![Orange is the government's tool, blue is mine, black is what happened.](../img/rail_crossings.png)

*Orange is the government's tool, blue is mine, black is what happened.*

## Slip one: luck counted as danger

If a crossing has one crash in five years, is it dangerous or unlucky? The standard rule compares how much crossings really differ with how much is chance. The agency's report cites that rule, but counts chance as part of the real difference. So a crossing's own five years always get at least half of the say, even when they hold a single crash or none.

## Slip two: a factor of 365

With only the first slip the numbers still don't fit. They do when traffic is divided by 365. I noticed it on Maryland, wrote it down, and then opened Delaware. All 58 numbers I read there fit within 4%. Without the 365 they are off by 176%.

## How it was tested

Every crossing record was put back to how it looked on each January 1, with only the crashes known by then. I fixed six claims after looking at 2012 to 2018, then opened 2020 to 2025 once.

## What went wrong

- Two of the six claims failed. I had promised 20% more crashes found at the riskiest 1%, it was 16%.
- I had also claimed that repairing the first slip alone clearly improves the order. It hardly does.
- I called my copy "as printed", but one equation in the report has a bracket in the wrong place and I had repaired it without saying so. The checker caught it.

## Links

- [The full page with every number](https://github.com/yoitsblang/official-forecasts-tested/blob/main/findings/18-rail-crossings.md)
- [The government's tool](https://safetydata.fra.dot.gov/gxaps-app/)
- [The agency's report from 2020](https://rosap.ntl.bts.gov/view/dot/53342/dot_53342_DS1.pdf)

[All finds](../README.md)
