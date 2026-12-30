# 353,062 quasars measured twice, and the mistake behind half the clashes

**Two sky surveys measured the same 370,406 quasars. For 4,340 they give completely different answers, and a third of those survive both surveys' own quality checks.**

*Space. Solid: two separate ways of checking agree.*

## In plain words

A quasar's distance is read off its spectrum: you find a bright line of glowing gas, you see how far it has slid towards red, and that tells you how far away it is. The whole thing rests on knowing WHICH line you are looking at.

Two surveys, DESI and SDSS, have both done this for the same 353,062 quasars. Almost always they agree. But 2,675 times they differ by more than one percent, and 1,239 of those are not small differences at all, they are completely different answers, as in one survey says three billion light-years and the other says eleven.

We took the 1,239 serious ones and asked a simple question: if you divide one answer by the other, does the number you get match the ratio between two real emission lines? Because if survey A called a line Lyman alpha and survey B called the same line carbon four, the two distances come out in exactly that ratio, every time. It is a fingerprint.

568 of the 1,239 carry such a fingerprint, which is 45.8 percent. The chance control, 500 made-up line lists run through the same code, catches 25 on average and at most 145. So this is not luck.

And the two surveys fail in opposite directions. When the pair is carbon four read as Lyman alpha, SDSS gives the bigger distance 128 times out of 135. When it is hydrogen alpha read as the oxygen line, DESI gives the bigger distance 62 times out of 63. Each survey has its own characteristic way of being wrong.

Then we asked the obvious next question: do the surveys' own quality flags catch this? They catch a lot. A spectrum SDSS has flagged disagrees with DESI 46 times more often than a clean one, so nobody should ignore that flag. But 1,343 of the 4,340 serious disagreements survive with both flags clean, and the mistakes left behind are the same mistakes in the same proportion: 46 percent of the clean ones sit on a line swap, against 43 percent of the flagged ones. A flag measures how well the fit matches the data, and a line swap fits beautifully. That is the whole problem.

Last step: can we say who is wrong? For ten of them, yes, and the proof is a picture. A quasar at that distance is a dot, because its galaxy is too far to see. A galaxy nearby is a visible smudge. We wrote that rule down before looking, with a control on objects the two surveys agree about: a bright smudge turns out to be a real far quasar 19 times in 25,747, which is 0.07 percent. Eight of the ten sit in Sloan's catalogue as quasars at the edge of the visible universe, redshift 4 to 6.6, and every one of them is a plain nearby galaxy. Two go the other way and Sloan is the one that is right.

One more thing, found by counting afterwards rather than by a test, and we say so on the page. A quasar far enough away is used for a different job: the hydrogen clouds between us and it eat notches out of its light, and mapping those notches is one of the ways the expansion of the universe is measured. Whether a quasar is used that way is decided by its catalogue distance. DESI gives the span of that sample as redshift 1.77 to 4.16. So we asked how many of the disagreements straddle 1.77, and the answer is 1,242 of the 353,152 clean pairs. Then the surprise: all ten objects the picture test had decided are straddlers, which we did not choose. Two of them sit inside DESI's own range at 2.12 and 1.99 while the picture says they are ordinary galaxies at 0.33 and 0.27, both from hydrogen alpha being read as magnesium.

And then the strongest piece, which needs only one survey. DESI looked at many of these quasars twice, on separate nights, with different exposure lengths. In the file we were already using there are 60,316 such repeat pairs. For 198 of them the same telescope, running the same program on the same object, came back with two answers that differ by more than one percent, for 99 by more than ten percent, and it marked both answers clean. Sixty of those 99 sit on a named line swap; 500 made-up line lists catch one. There is no position matching to argue with here and no second survey to blame.

DESI only publishes one of the two, so these are not 99 wrong entries. We checked whether it keeps the better one. Of the 198, 33 also have a clean Sloan spectrum. Sloan is closer to the published value 20 times and closer to the one DESI threw away 13 times. For a coin toss that is p = 0.30. On the objects where DESI disagrees with itself, its choice of which answer to print is no better than a coin, and the longer exposure is not the winner either.

## Why it matters

- These are not obscure objects. They are in the public catalogues people build samples from, and a wrong distance on a quasar moves it by billions of light-years.
- The fingerprint makes them findable. You do not need to re-measure a spectrum to spot this kind of error, you only need the two numbers and a pocket calculator.
- Knowing that each survey fails in its own direction means you can predict which way a given catalogue leans before you check anything.
- Everyone who builds a sample from these catalogues cuts on the quality flag and assumes the rest is safe. Two thirds of the bad cases do go away. The third that stays is invisible to that cut, and now there is a number for it.
- A wrong distance here is not just a wrong entry. It decides whether an object is used to measure the expansion of the universe at all.
- A survey disagreeing with itself is the cleanest possible proof that the quality flag is not measuring what people use it for. Nothing can be blamed on matching two catalogues, because there is only one catalogue.

## What is not proven

- For one single object the ratio says a line pair fits, not which survey got it wrong. The direction counts are a statement about the pile, not about any one quasar.
- 671 of the 1,239 serious clashes have no named fingerprint. We do not know what went wrong there.
- The two catalogues were matched by sky position at one arcsecond, so a few pairs could be two different objects. The surveys' own official cross-match list would settle it; the service that holds it refused every request all morning.
- This covers the bright quasars the two surveys share. Fainter objects and other kinds of object were not tested.
- Nobody outside has checked this yet.
- The DESI side is graded only by its warning flag, because DESI's own confidence number is not served by the interface we used. A stricter DESI cut might remove more.
- Ten objects out of 1,343. The picture test is sharp but narrow: it only speaks when the object is bright and clearly a smudge.
- The straddle count was made after the data was in hand, so it is a count and not a test, and the page labels it that way. A straddle means the two surveys disagree, not that either is wrong. The real forest sample also applies cuts we cannot check from public files, so passing the distance condition is not the same as being in it.
- Objects that get observed twice are not a random sample of the survey, so none of these rates can be read as a rate for DESI as a whole. Sloan is a second opinion, not the truth, and in 6 of the 39 it agrees with neither DESI value. The 20-to-13 split rests on 33 objects and would move with a few more.

## What comes next

- Ask the DESI team whether the two objects inside the forest range are in the catalogue they actually used.
- Find a way to decide the other 1,333.
- Send the 1,343 clean-flag cases to both survey teams, who can fix them at the source.
- Get the official cross-match list and repeat the whole thing on it.
- Look at the 671 clashes with no fingerprint and find out what they are.
- Send the list to both survey teams, who can fix the entries at the source.

## The numbers

| | |
|---|---|
| Quasars measured by both surveys | 353,062 |
| Disagree by more than 1 percent | 2,675 |
| Completely different answers (over 10 percent) | 1,239 |
| Of those, with a named line swap | 568 (45.8 percent) |
| Same count from 500 made-up line lists | 25 on average, 145 at most |
| SDSS gives the larger distance | 915 of 1,239 (74 percent) |
| Carbon four read as Lyman alpha | 135 cases, SDSS higher in 128 |
| Hydrogen alpha read as the oxygen line | 63 cases, DESI higher in 62 |
| Flagged spectra disagree more often by | 46 times (17.4 percent against 0.38) |
| Serious disagreements left after a flag cut | 1,343 of 4,340 (30.9 percent) |
| Line swaps among them, clean against flagged | 46.2 percent against 43.2 percent |
| Cases the picture decides | 10, with 0.3 expected by chance |
| Of those, Sloan entries at redshift 4 to 6.6 | 8, all nearby galaxies |
| Pairs straddling the forest-sample edge at redshift 1.77 | 1,242 of 353,152 (0.35 percent) |
| Of those, on a named line swap | 341 (27.5 percent) |
| Decided objects that are straddlers | all 10 |
| Decided against DESI inside its own forest range | 2 (at 2.12 and 1.99, really 0.33 and 0.27) |
| DESI quasars it measured twice, both clean | 60,316 pairs |
| Pairs where DESI contradicts itself by over 10 percent | 99 |
| Of those, on a named line swap | 60 (60.6 percent) |
| Same count from 500 made-up line lists | 1 on average, 10 at most |
| Sloan nearer DESI's published value | 20 of 33 (p = 0.30, no better than chance) |

## The question we started with, and got wrong

This began with an argument about one single quasar, where the feature that decides its distance sits exactly where a telescope's blue and red cameras are joined together. So we asked the obvious next question: do the camera joins cause these errors generally?

The first answer said yes, at better than six standard deviations. It was wrong. The control we had built was not an exact mirror of the test, so it was measuring something slightly easier. When we rebuilt the control to run through the identical code, the signal vanished: the real camera joins are beaten by 40 of 200 made-up joins.

The check that settled it was a plot, not a number. The disagreement rate climbs smoothly from 0.3 percent to about 4 percent straight across both camera joins and keeps climbing past the far edge. Nothing happens at the joins. The rate tracks redshift, not hardware. We left that failure on the public page, with both mistakes, because the search that produced the real answer is the same search.

## Why a ratio is proof

Redshift is measured as a ratio: the wavelength you see divided by the wavelength the line has at rest. So if two surveys pick different lines for the same single feature in the same spectrum, the two redshifts they report are locked to each other by the ratio of those two rest wavelengths. Carbon four sits at 1,549 angstrom and Lyman alpha at 1,216, so one answer will be 1.274 times the other in (1+z), to within the measuring noise.

We tested all 54 pairs from nine common lines, with a tolerance of 0.4 percent. The set-level control matters more than any single match: a made-up list of 54 ratios spread over the same range picks up 25 real clashes by accident. The true list picks up 600. The excess is the result.

## Why a quality flag cannot see this

A quality flag answers one question: how well does the fitted model match the spectrum? If the fit is poor, the flag goes up. That catches noise, bad sky subtraction, a broken camera, a spectrum of nothing at all.

A line swap is the opposite case. The program has put the wrong name on a real, strong, well-shaped emission peak. The fit is excellent. The flag has nothing to complain about. So the flag is blind to this failure by construction, and the measurement shows it: among the spectra the flag passes, the share of disagreements that are line swaps is the same as among the ones it rejects.

We also wrote down the first version of this question, noticed it answered itself because the earlier sample had already thrown the flagged spectra away, and said so in the open before pulling the data again. Both the wrong question and the right one are in the rules file.

## Half the picture test worked and half of it did not

The rule had two halves. A bright smudge means the far answer is wrong. A dot means the near answer is wrong. The control said the first half is almost never wrong, 0.07 percent, and that the second half is wrong more than half the time, because plenty of ordinary nearby quasars look like dots at that faintness.

So the second half was thrown out along with the 141 verdicts it had produced, and only the ten from the working half are kept. That split was written down before the answers were read, which is the only reason it can be reported this way instead of being quietly dropped.

For redshifts above 5 this kind of mistake is already known: Jha, Harikumar and Wadadekar went through Sloan's list of the most distant quasars in 2026 and found 125 nearby ones hiding in it, by eye. They published a count and one example, not a list, so we cannot say which of our six are theirs and we assume most are. What is new is a rule with a measured error rate instead of an eye, two objects below redshift 5 that their search leaves out, and two mistakes on the DESI side that nobody has looked for this way.

## Where the ten decided objects land

This part was not predicted in advance. We had the pairs already, and we asked a question the pairs could answer: how many of the disagreements cross the line that decides whether a quasar is used for the hydrogen-forest measurement. DESI's 2024 cosmology paper gives that span as redshift 1.77 to 4.16.

1,242 of the 353,152 clean pairs cross 1.77. In 533 of them DESI's number puts the object in and Sloan's does not, in 709 it is the other way round, and 341 sit on a named line swap. Magnesium read as Lyman alpha is the commonest, 104 times.

Then the part we did not arrange: every one of the ten objects the picture test had already decided is a crossing. Eight are Sloan entries above redshift 4 that are nearby galaxies. The other two are inside DESI's own range, both bright, both clearly extended, both with the same fingerprint of hydrogen alpha named as magnesium: J210200.43+000501.9, which DESI puts at 2.12 and the picture at 0.33, and J134748.07+404632.6, which DESI puts at 1.99 and the picture at 0.27.

What this does not say: the published forest catalogue is not everything above 1.77. It applies further cuts, part of it is inspected by eye, and we cannot check those from public files. Only the two objects above are decided, and they are decided by the picture, not by the count.

## One survey against itself

Every comparison before this one needed two catalogues matched by sky position, and a reader can always answer: maybe they are not the same object, or maybe one survey is simply the worse one. Repeat observations remove both objections.

DESI observed many quasars twice. In the clean-redshift file this work is built on, 60,316 rows share a position with another row to the last decimal place, on 56,833 distinct positions. DESI's own records show these are separate observations with different exposure times, usually one long and one short, not a stacked spectrum and its parts. Only 130 of the pairs give exactly the same number, so they really are two measurements.

198 of them differ by more than one percent, 99 by more than ten, 64 by more than thirty. 66 of the 198 and 60 of the 99 sit on a ratio that a swapped line name would produce. The control, 500 made-up ratio lists of the same size, catches one on average and ten at worst. The commonest are carbon four read as Lyman alpha, hydrogen alpha read as magnesium, and oxygen two read as helium two.

DESI prints only one of the two. Is it the better one? Of the 198, 39 also have a clean Sloan spectrum and 33 have both DESI rows on record. Sloan is nearer the published value 20 times and nearer the discarded one 13 times. That is p = 0.30, which is a coin toss, and the longer exposure is not winning either: the published rows averaged 1,748 seconds against 1,150. The sharpest single case is a quasar DESI prints at redshift 1.0041 that its own other observation and Sloan both put near 2.63.

What this cannot say: objects picked for a second look are not a random sample, so no rate here is a rate for the survey. Sloan is a second opinion, not truth, and agrees with neither value in 6 of the 39. The three headline counts were worked out before the rule was written down, and the rules file says so.

## Links

- [The full page, list and code](https://github.com/yoitsblang/missed-explosions/blob/main/two_surveys/README.md)
- [The 2,675 disagreements, as a table](https://github.com/yoitsblang/missed-explosions/blob/main/two_surveys/data/disagree_list.csv)
- [The quasar distances work this grew out of](https://github.com/yoitsblang/missed-explosions/blob/main/quasar_distances/README.md)

[All finds](../README.md)
