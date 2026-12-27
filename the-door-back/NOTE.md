# The door back: what fairness to the innocent already commits you to

25 December 2026.

**Safety first.** This is about many ordinary wrongs over a long time, seen by people who judge from a record. Some single acts are so dangerous that a person has to be kept away at once and, if need be, for good. (Whoever makes this exception accepts some chance of doing it to an innocent person.) A way back into a group is never a right to come back into the life of someone who was hurt.

## In plain words

People slip. Cheats do wrong on purpose. Those who judge see only what is done, never the heart.

1. No limit on the number of wrongs spares an ordinary person for ever, and a short memory doesn't either.
2. No rule that can stop a cheat is safe from hitting an ordinary person by mistake.
3. **So if you insist, without any exception, that no ordinary person is ever lost for good, you have already insisted on the same for everyone who becomes an ordinary person, whatever is on his record, as long as an ordinary person could have that record too (a false accusation is enough).**
4. And that doesn't hand the group to cheats. If conduct can still be seen at a safe distance, there is a rule that never loses an ordinary person for good, in the end lets the changed back in, and stops steady cheats with hardly more harm than locking them out. Those who behave only while watched do more harm (33 wrongs against 3), and someone who fell back many times waits long.

Number 3 is the conclusion. Held without exception, fairness to the innocent and mercy to the changed can't be had one without the other by a judge who sees only the record.

All this is about endless time. In a life of fixed length, a rule that can still have a cheat outside at the end can have an ordinary person outside at the end too, and someone who changes shortly before the end is not back yet.

## Exactly

Rounds 1, 2, 3, … In each a person does right or wrong. "Chance" always means chance given everything that happened so far. An **ordinary person** does wrong with chance m each round, 0 < m < 1. (A false accusation counts as a wrong on the record.) A **steady cheat** does wrong with chance c, m < c < 1. A **rule** decides after each round, from the record so far (and dice, if it likes), who is inside. **Lost for good** means: from some round on never inside again.

**Theorem 1 (counting, and short memory).** (a) If a person's chance of a slip never falls below some ε > 0, he passes any limit N with certainty; an ordinary person on average after (N + 1)/m rounds. (b) Suppose a rule puts people out for good and, from round L on, decides from the last L rounds alone, in the same way every round. Then from round L on it puts out every ordinary person, with certainty, or nobody at all.
*Proof.* (a) Slips keep coming at a rate of at least ε. (b) If some record of L rounds triggers it, an ordinary person produces that record in each separate block of L rounds with the same chance above zero, and there is no end of blocks. ∎

**Theorem 2 (no certainty).** If a rule has any chance of ever putting out a steady cheat, it has some chance of putting out an ordinary person.
*Proof.* Some finite record puts the cheat out with a chance above zero. An ordinary person produces the same record with a chance above zero. ∎

**Theorem 3 (one demand, not two).** For every rule that sees only the record, these say the same:
(J) an ordinary person is never lost for good (chance zero);
(M) whoever becomes an ordinary person at some round, whatever he did before and for whatever reason, is never lost for good (chance zero).
*Proof.* (M) contains (J): take someone who was ordinary from the start. Now assume (J), and take someone who changes at round n with record h. An ordinary person has record h at round n with a chance above zero. If someone with record h who is ordinary from then on were lost for good with a chance above zero, then an ordinary person would be too, since his later rounds follow the same chances and the rule has the same record and the same dice. That contradicts (J). ∎

**Addition (why "almost never" isn't enough).** If a rule loses an ordinary person for good with chance at most δ, Theorem 3's proof only gives δ divided by the chance of the record h, which soon says nothing. And that is what happens: if a rule never lets anyone back and puts steady cheats out with certainty, a steady cheat who changes at round n is already lost with a chance that goes to 1 as n grows, however small δ is.

**Theorem 4 (and cheats can still be stopped).** Suppose conduct is also seen outside, at a safe distance. Give each wrong a = ln(c/m) points and each right round −b, b = ln((1 − m)/(1 − c)). Let g(n) = ln n · ln(e + ln n) and W = Σ e^(−g(n)) ≈ 2.284. The rule:
- *Inside, stay number k = 0, 1, 2, …:* put the person out as soon as, counted from some starting round n of this stay, the points reach ln(2^(k+1)·W/α) + g(n).
- *Outside, time number k:* let him back in as soon as, counted from some starting round n of this time, the points have *fallen* by 2^k·ln(2W/α) + g(n).

Let r* = b/(a + b); then m < r* < c. The rule does all of this at once:
(i) someone whose chance of a slip is never above m is ever put out with chance at most α/2;
(ii) whoever from some round on keeps his chance of a wrong at or below some r < r*, whatever he did before, is from some time on inside for good, with certainty;
(iii) whoever from some round on keeps it at or above some r > r* (r < 1) is from some time on outside for good, with certainty, and the wrongs he does inside after that round are finite in number;
(iv) by any plan whatever, the wrongs done inside in t rounds are at most r*·t plus a term of the size (log t)²; and someone who behaves outside but does wrong inside with a chance of at least r > r* does only of the size (log t)² of them, on average and almost surely.
*Proof.* For chances at or below m, e^(points) counted from a fixed start never rises on average. By Ville's inequality the line for start n is ever reached with chance at most α·e^(−g(n))/(2^(k+1)·W). Adding over n gives α/2^(k+1). That is (i) with k = 0.
For chances at or below r with 0 < r < r* the points drift down, and there is a θ > 0 such that e^(θ·points) never rises on average (the function ln(r·e^(θa) + (1 − r)e^(−θb)) is 0 at θ = 0, starts downwards and grows without limit). Since Σ e^(−θ·g(n)) is finite for every θ > 0, stay number k ends with chance at most a constant times 2^(−θk). These add up, so only finitely many stays that begin after the change ever end (the stay running at the change can end once more). Every time outside ends with certainty, because the points drift down. That is (ii). Reversing the sign gives (iii); its lines grow at least as fast.
(iv) In a stay, counting from its first round, w wrongs in s rounds satisfy wa − (s − w)b ≤ ln(2^(k+1)·W/α) + a. Time outside number k lasts at least 2^k·ln(2W/α)/b rounds, so by round t there have been about log₂ t stays at most. Add up. ∎

So nothing in the rule ever says "for good". The steady cheat ends up outside for good because he never becomes someone else, and the door is open the whole time.

For every line s between 0 and 1 there are m and c with r* = s (fix m < s; as c rises from s to 1, r* moves without jumps from below s to 1). In the long run only the line matters. How fast the rule works and how often it errs also depend on m, c and α.

## Tried out

m = 1%, c = 20%, α = 1 in 1,000, 10,000 rounds, 300 people of each kind (1,500 ordinary ones for the two weighing rules). `check/trial.py`; the last row comes from `trial.py last`, and a full run gives slightly different digits there because the random numbers are drawn in another order. A wrong counts +3.00, a right round −0.213, the first line is 8.43, r* = 6.64%.

| Rule | Ordinary people inside | Ordinary but clumsier (4%) inside | Changed at round 5,000: inside | Wrongs by a steady cheat | Wrongs by a trusted person after turning bad at 5,000 | Wrongs by a two-faced one | Wrongs by a sly one |
|---|---|---|---|---|---|---|---|
| Never put anyone out | 100% | 100% | 100% | 2,000 | 998 | 10,000 | 10,000 |
| Seven strikes | 0% | 0% | 0% | 8 | 0 (long gone) | 8 | 7 |
| Three wrongs in fifty rounds | 0.3% | 0% | 0% | 3 | 0.1 (long gone) | 3 | 400 |
| Weigh, out for good | 100% | 88% | 0% | 4.5 | 13.5 | 3 | 666 |
| **Weigh, door back** | **100%** | **100%** | **100%** | **4.5** | **13.7** | **33** | **666** |

Two-faced: does wrong every round he is inside and behaves outside. Sly: does wrong whenever it will not get him put out. Someone who changed after 100 bad rounds was back 84 rounds later (nine in ten within 110); after 5,000 bad rounds 150 rounds later (nine in ten within 182). The proof asked for doubles with each return: a two-faced person who truly changed at round 5,200 waited about 5,800 rounds.

The door's price in this model: 30 more wrongs by the two-faced, none by the steady cheat. The sly one is held to 6.66%, with or without a door.

Dividing line (`check/line.py`, 20,000 rounds): share of the last quarter spent inside, for people who do wrong 1%, 3%, 5%, 6%, 8%, 10%, 20% of the time: 100%, 100%, 99.0%, 33.6%, 0.3%, 0.0%, 0.0%. So there is a grey zone just under the line. Theorem 4(ii) says someone at 6% ends up inside for good, and it is true, but it takes far longer than any life. Whoever sets a line should set it well above what he expects of ordinary people.

## What it says and does not say about Christianity (a reading, with Christian claims named)

- Matthew 18 has an exit (verses 15–17) and then refuses a count: "Up to seven times?" "not just seven times, but seventy-seven times!" (21–22, BSB). An exit and no count is the shape Theorems 1 and 4 arrive at. Matthew's own reason is another one: the servant who had been forgiven far more. This is about forgiving. It does not tell anyone who is being hurt to stay or go back.
- Luke 17:3: "If your brother sins, rebuke him; and if he repents, forgive him." 2 Corinthians 2:6–8: the punishment "is sufficient for him … you ought to forgive and comfort him". That door opened to sorrow and repentance (2 Corinthians 7:9–10), not to a clock. The door of Theorem 4 opens to changed conduct, the only part of repentance a record can show (Matthew 3:8).
- Matthew 13:28–30 is a neighbour of Theorem 2: acting too early harms the good ("you might uproot the wheat with them"). The servants can see the weeds; the danger is to the wheat. It is no reason to leave an abuser in place (1 Corinthians 5:11–13). Chrysostom gave both reasons for waiting: the saints would be pulled up too, and weeds may yet become wheat. He was speaking against killing heretics, not against every exclusion.
- Psalm 130:3 makes a similar point about a far stricter judge: if every wrong were counted, nobody could stand.
- God is not in the position of these theorems. "Man sees the outward appearance, but the LORD sees the heart" (1 Samuel 16:7). His mercy is not a repair for his mistakes. It is a gift. For us mercy is a gift too. Theorem 3 adds only this: a group that will never lose an innocent person for good must also leave a way back for the changed. Nobody who was hurt owes them closeness.
- The door back is for this life. Historic Christianity teaches that the final judgment is final (Matthew 25:46).
- Weighing good against bad is a rule for people judging people. It is not how Christianity says anyone is made right with God (James 2:10; Romans 3:23–26; Hebrews 10:17).

## Best objections

1. *"Nobody asks for zero. One innocent in a million is fine."* Then Theorem 3 doesn't bind, and the price is in the Addition: nearly everyone who changes late is lost. Whoever chooses that should say so. In the model it buys nothing against steady cheats (4.5 wrongs with and without the door) and 30 wrongs against the two-faced.
2. *"Who pays for the door? Those who are wronged by the ones who come back falsely."* True for the two-faced. The trial at a distance and the doubled proof keep it small, and it never goes to zero. Where one wrong is unbearable, number 3 has to give way, and the group should say so openly.
3. *"That nobody innocent may be lost for good is a moral premise."* Yes. The theorem doesn't give it to you. It tells you what you have signed when you hold it.
4. *"No one becomes exactly an ordinary person."* Theorem 4(ii) doesn't need it: below the line is enough.
5. *"Putting right a mistake isn't mercy; mercy is for the guilty."* Right, and that is why Theorem 3 says something: the two are different, and a judge who sees only the record can't promise the one without exception and withhold the other.

## Who had what

Search of 25 December 2026 (web; free copies read in part). **The mathematics behind Theorems 1, 2 and 4 is not new.**
- Rubinstein 1979 (offences that may have been committed by accident, repeated game: punish when the record is worse than an allowance that shrinks towards the true rate) and Rubinstein & Yaari 1983 (*J. Econ. Theory* 30, 74–97): a careful person is penalised only finitely many times, with certainty. Their closing remark, credited to Aumann and Neyman, has error levels with a finite sum, evidence counted afresh after each punishment, and punishments that end. That is the skeleton of Theorem 4. (Read in the relevant parts, 25 December 2026.)
- Radner 1981 (*Econometrica* 49, 1127), 1985 (*Econometrica* 53, 1173), 1986 (*Rev. Econ. Studies* 53, 43): repeated agreements watched imperfectly. Capitaine and others 2026, "Test-then-Punish" (arXiv 2603.05619): Ville's inequality, permanent punishment.
- Same shape in computing: Chandra & Toueg 1996, who take from Dwork, Lynch & Stockmeyer 1988 (*J. ACM* 35, 288) the idea of waiting longer after each false suspicion.
- Statistics: Ville 1939; Wald 1945 (*Ann. Math. Stat.* 16, 117); Darling & Robbins 1968 (*PNAS* 61, 804). Watching for a change with a test restarted along the way: Page 1954 (*Biometrika* 41, 100), Lorden 1971 (*Ann. Math. Stat.* 42, 1897). (References checked; Lorden not read.)
- Theorem 3 has a two-line proof. Its engine is standard: under noisy watching every finite record has a chance above zero for every type. That "full support" assumption drives Cripps, Mailath & Samuelson 2004 (*Econometrica* 72, 407), who show that reputations wear off under it. I found nobody drawing the conclusion of Theorem 3, as mathematics or as an argument about justice and mercy, in two rounds of web searching (25 December 2026). That is weak evidence. Nearest: Yost 2019 (institutions that can err must be able to put things right, so no irrevocable punishment); Vinter v UK 2013 (a prospect of release); Blumstein & Nakamura 2009 (*Criminology* 47, 327: after how many clean years an old record stops telling anything); Chrysostom, Homily 46 on Matthew.
- So: an essay with full credit, and one small observation that may be new.
