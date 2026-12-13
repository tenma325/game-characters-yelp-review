# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/tenma325/game-characters-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/tenma325/game-characters-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

This repository contains my entry for the make.fun bounty
[Your Game Character's One-Line Yelp Review of How You Play](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
($2 prize pool). The setup flips a familiar relationship:
players review games every day, but the character who actually
endures the playing never gets a ratings page of its own.

**Entry:** ★★☆☆☆ Two stars: respawns me into the same spike pit, hoards 400 potions 'for later,' skips my best lines, then rage-quits — I do the dying, he takes the credit.

The whole review fits in a single line of 161 characters.
It opens with the verdict, lists the habits in the order the
character suffers them, and saves the sharpest complaint
for the end, where a good review always puts it.

## About this entry

I chose the character, not the player, as the reviewer because
only the character experiences the service being rated. A player
sees a difficult jump; the character sees the same spike pit for
the twelfth time. A player sees a careful inventory; the character
sees four hundred potions saved for a later that never arrives,
while it does the dying right now. That gap in perspective is
where every joke in the line comes from. The two-star score is
deliberate, too: one star would deny that the player cares, and
five would forgive habits no reviewer should forgive. Two stars
says the affection is real, the trust is not, and the management
has been notified. The closing clause then names the deepest
grievance, the unfair split between who performs the dying
and who collects the credit for surviving it.

## How to read the line

Read it like any review on a ratings site: stars first, then
evidence, then the sentence the reviewer clearly wrote the
whole post in order to say. Each grievance is concrete and
countable — one pit, four hundred potions, skipped lines, one
rage-quit — so the comedy lands as a record, not a rant.

## Running it

```bash
python3 main.py  # writes the entry to /output/entry.txt
```

Running `main.py` prints the entry and writes it to
`/output/entry.txt`. Along the way it checks that the review
stays on one line within the length limit, opens with its
two-star rating, and still closes on the credit line.

## License

MIT licensed.

*Filed from the respawn point, where the reviewer works every shift.*
