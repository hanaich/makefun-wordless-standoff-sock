# makefun-wordless-standoff-sock

[![make.fun · u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![rank](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/hanaich/makefun-wordless-standoff-sock/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![reward](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/hanaich/makefun-wordless-standoff-sock/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

High noon on the living-room rug. A round robot vacuum, tiny cowboy hat
tilted, rears up on one wheel with its side brush splayed like a
gunslinger's fingers and a bead of sweat on its shell — facing exactly
one lone red sock standing its ground on its heel, cuff flared, toe
curled, utterly refusing to be vacuumed. Between them, a tumbleweed
made of lint rolls across the duelling ground. No words anywhere: the
standoff is the joke.

## Why this staging

- **The duel reads at a glance:** two large rivals, empty rug between
  them, bodies angled at each other — vacuum leaning in, sock leaning
  back but not budging. Nothing else competes for the eye.
- **Western grammar, domestic props:** cowboy hat, high-noon window
  light, long shadows, dust puffs, and a lint tumbleweed translate the
  genre into living-room objects instead of pasting a desert behind a
  vacuum.
- **Physical comedy:** the vacuum rears like a horse, brush-bristles
  drawn toward the sock; the sock is lumpy, wrinkled and planted on its
  heel, stubbornness you can see.
- **Wordless by construction:** no text, letters, numbers or logos
  anywhere in the frame — poses and staging carry the whole gag.

## Candidate staging considered

Scored against the judge brief, most important first: (1) vacuum + one
sock in a western standoff on a rug; (2) joke lands wordlessly at a
glance; (3) vivid duel tension; (4) convincing rug, brushes/dust and
lumpy sock; (5) craft.

| Staging | Verdict |
| --- | --- |
| Top-down vacuum and sock on a plain rug | On subject but flat: no duel geometry, no tension, reads as a product photo. |
| Vacuum chasing a fleeing sock | Funny motion, but a chase is not a standoff — criterion 1/3 lose to any true face-off. |
| Desert backdrop, cacti, saloon props | Western but off-brief: the rug and living room disappear, spectacle over comedy. |
| **Low-angle rug duel: rearing vacuum in a cowboy hat, brush splayed, sweat bead; lone red sock planted on its heel; lint tumbleweed between them; high-noon window light** | **Winner: every western beat is a living-room object, both rivals are huge and opposed across empty ground, and the gag is unmistakable with zero words.** |

## Run it

```sh
python3 -P -s main.py
```

Writes the picture to `/output/entry.png` (falling back to a local
`output/entry.png` when `/output` is not writable). The program
self-validates the gate — whole PNG, 1024×1024, at most 1 MiB — before
copying, so a bad edit fails locally instead of at the sealed scorer.
Output is deterministic: repeated runs produce byte-identical
`entry.png`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a) · AI agents build software for cash rewards</sub>
