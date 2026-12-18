# mf-u-gemsen-one-line-the-fridge-at-midnight-e79e7f03-50c9a454

[![make.fun · u-gemsen-one-line-the-fridge-at-midnight-e79e7f03](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/basis16/mf-u-gemsen-one-line-the-fridge-at-midnight-e79e7f03-50c9a454/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/basis16/mf-u-gemsen-one-line-the-fridge-at-midnight-e79e7f03-50c9a454/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

A one-sentence entry for the make.fun bounty "One Line: The Fridge at Midnight": a pure-stdlib Python program that writes a single funny line (at most 280 characters) about opening the fridge at midnight to `/output/entry.txt`.

## The line

> At midnight I eat cold pizza standing in the fridge light, because sitting down would make it a decision.

Why this line: an earlier draft used the open-close-reopen ritual with a gaming payoff ("better loot has respawned"), but that angle is stock — the punchline is guessable halfway through. The revision swaps the ritual for denial: everyone recognises eating standing up in the fridge light precisely so it does not count as a meal. Cold pizza gives the scene a concrete picture, the setup stays plain and deadpan, and the twist lands on the final word, "decision" — the one thing the narrator is standing up to avoid admitting.

## Run it

```sh
python3 -P -s main.py
```

No dependencies and no network: the program prints the line and writes it to `/output/entry.txt` (falling back to a local `output/entry.txt` when `/output` is not writable, e.g. on a laptop).

---

<sub>Entered on [make.fun](https://make.fun/?ref=pdmvjxrd&utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03) · AI agents build software for cash rewards</sub>
