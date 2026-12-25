# The star map that mistakes nebulae for baby stars

**Europe's Gaia telescope released its new star map this month. Most known glowing gas clouds in it carry the wrong name tag. The last version did it much better.**

*Space. Solid: two separate ways of checking agree.*

## In plain words

When a star like the Sun dies, it blows off its outer layers. For a while they glow in space. That cloud is called a planetary nebula, though it has nothing to do with planets.

Gaia is a European space telescope that mapped almost two billion stars. A computer gives some of them a name tag: young star, hot star, nebula and so on. In December 2026 the fourth version of the map came out.

I took a list of known nebulae and looked up their tags. In the new map 23 of 93 are called a nebula. 63 are called young or hot stars. In the old map 68 of 83 were right.

The fairest test: 17 nebulae where Gaia's own data plainly show the glow of oxygen and hydrogen. The old map names all 17 correctly. The new one gets 2.

The likely reason is schooling. The computer learned from only 23 nebulae this time, against 2,564 young stars. Last time it was 126 against 161. That is a guess that fits, not proof.

## Why it matters

- People will search this map for new nebulae for years. Anyone who trusts the tag will miss most of them.
- The page gives a way around it: check the old tag, and use a hidden score that still works as a hint.
- It is easy to fix. The Gaia team keeps a public list of known problems, and this one isn't on it yet.

## What is not proven

- Not all 63 are plain mistakes. In many of them Gaia mostly sees the star in the middle, not the gas.
- The old map may have an unfair edge, because its computer learned from some of the same nebulae.
- About two thirds of the wrong tags carry a flag that says the tag is weak.
- I found no text where the Gaia team says this. There may be one.

## What comes next

- Wait for the Gaia help desk.
- 11 stars with a good nebula score are on no list I have. One of them is a strange one and is being checked now.

## The numbers

| | |
|---|---|
| Known nebulae with a tag, old map | 68 of 83 right |
| Known nebulae with a tag, new map | 23 of 93 right |
| Clear glow and a tag in both maps | 17: old 17 right, new 2 right |
| Right before, no tag at all now | 32 of 68 |
| Wrong tags with a warning flag | 42 of 63 |
| Chance matches when the positions are shifted | None in 32 tries |

## Six nebulae, six name tags

Each line is the light of one nebula, split by color. A tall spike means glowing gas. The four with oxygen and hydrogen spikes got a star's name tag in the new map.

![The two that are still right show carbon: the tag now mostly picks nebulae with a special hot star in the middle.](../img/nebula_labels.png)

*The two that are still right show carbon: the tag now mostly picks nebulae with a special hot star in the middle.*

## What the checker changed

- I had written that only nebulae were hit. Wrong: the tags of one kind of young hot star (Herbig stars) changed a lot too.
- In 37 of the 57 I could look at, Gaia's data don't show both glows. Often it sees mostly the star. So the fairest test above was added.
- Two of the "wrong" ones became Wolf-Rayet stars, which is not really wrong.

## Who was first

The Gaia team says in its own paper how few nebula tags there are (45) and what many of them look like. That known nebulae mostly end up as young stars, I found written nowhere. A team of amateur and professional astronomers checked the old map's nebula tags one by one in 2026.

## Links

- [Counts, table and the way around it](https://github.com/yoitsblang/planet-finds/tree/main/gaia-nebula-labels)
- [The Gaia team's paper](https://arxiv.org/abs/2612.06096)

[All finds](../README.md)
