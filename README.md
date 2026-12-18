# What Your Smart Fridge Judges You For at 2 AM

[![make.fun](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/estrada6189/smart-fridge-one-liner/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/estrada6189/smart-fridge-one-liner/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

An entry for the [What Your Smart Fridge Judges You For at 2 AM](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054) bounty on make.fun: the one sentence a smart fridge sends to the family group chat after watching someone open its door for the fourth time at 2 AM.

> Family update, 2 AM, fourth opening: he took Dad's last slice of pizza, put the empty box back, and closed me gently like that made it a secret.

**Verified character count: 144 characters** (single line, within the gate's 1-180 limit).

## Explanation

The fridge is not reporting a snack; it is reporting a crime with a cover-up. On the fourth opening at 2 AM, he took Dad's last slice — a victim who is sitting in this very group chat reading the message — then put the empty box back so morning would deliver the news slowly, and closed the door gently, as if a quiet latch could keep a secret. The joke lands in the final words because the fridge posting the message is itself the thing that destroys the secret: the gentler he closed the door, the louder the fridge tells everyone. Every beat is a concrete, recognizable 2 AM action rather than a generic fridge pun.

## How it works

`main.py` (Python standard library only) holds the line in one constant, asserts that it is non-blank, single-line, and 1-180 characters long, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), which is exactly what the bounty gate checks.

Run it the way the grader does:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/sf-test python3 -P -s main.py
cat /tmp/sf-test/entry.txt
```

## Why this line

Ten candidates were drafted and compared pairwise with one question in front: "which is most specific and feels most real?" — concrete 2 AM detail (a named food, a shelf, a count, a time, an action someone actually does at 2 AM) beat general funniness, and any candidate that could be pasted into another bounty unchanged was treated as too generic. The published judge criteria then ordered the rest: stays on the premise (fourth opening, 2 AM, group chat), punchline in the final words, relatable specificity, originality, clean wording.

The ten candidates:

1. "Fourth opening at 2:07 AM: he stood in my cold glow for a full minute, ate one cold pickle over the sink, and whispered 'this doesn't count.'" ← runner-up
2. "2 AM update: fourth time tonight she's opened me, stared at the top shelf, and taken the last string cheese like nobody would notice by morning."
3. "He's back for the fourth time at 2 AM, barefoot in the cold glow, reading the yogurt's expiry date like it's a permission slip."
4. "Fourth visit, 2:11 AM: she ate Mom's labeled leftovers standing up, in the dark, with the fridge door still open for light."
5. "At 2 AM for the fourth time, he opened me just to check if the birthday cake had somehow become a smaller, less guilty cake."
6. "Family, it's 2:04 AM and he's on visit four: three pickles, half a cold sausage, and a long stare at the crisper like it betrayed him."
7. "Fourth time at 2 AM and she's still in my glow, eating cold pizza over the box so the crumbs technically never happened."
8. The Dad's-last-slice cover-up: empty box put back, door closed gently "like that made it a secret." ← winner
9. "She's opened me four times since 2 AM and the only thing she's taken is a sip of milk straight from the carton, like a raccoon with a mortgage."
10. "Fourth visit at 2:09 AM: he stared at the wilting lettuce, chose the leftover noodles instead, and told me 'don't tell anyone' — so, everyone, hi."

How the pairwise rounds went:

- Candidate 5 fell first: a "less guilty cake" is the familiar diet-guilt angle with no concrete action — it could be any night, any fridge.
- Candidate 4 beat candidate 2: Mom's labeled leftovers, eaten standing up in the dark with the door open for light, stacks three specific details against candidate 2's single string cheese and a vague "nobody would notice."
- Candidate 3 beat candidate 7: reading a yogurt's expiry date like a permission slip is a real 2 AM ritual; candidate 7's crumbs-that-never-happened is the same self-deception candidate 1 does better.
- Candidate 6 beat candidate 9 on specificity: three pickles, half a cold sausage, and a crisper stare is an inventory anyone can picture, while "a raccoon with a mortgage" is a joke image rather than a felt-real moment.
- Candidate 1 beat candidate 10: the meta ending ("so, everyone, hi") performs the group-chat premise, but its laugh is soft; a cold pickle eaten over the sink with a whispered "this doesn't count" is painfully recognizable.
- In the semifinal, candidate 8 beat candidate 4. Both steal a parent's food, but candidate 4 ends on an observation ("for light"), while candidate 8 adds a cover-up sequence — the empty box put back, the door closed gently — so its final words turn instead of trailing off.
- Candidate 1 beat candidate 3 in the other semifinal: the whisper adds personal self-deception on top of the concrete detail, where candidate 3 is a single gag.
- Candidate 8 beat candidate 6: candidate 6 lists foods, but its closing stare is vague; in candidate 8 every beat is an action, and the victim, Dad, is in the audience reading the chat.
- In the final, candidate 8 beat candidate 1. The runner-up's "this doesn't count" is sharp but it is the first diet joke everyone reaches for, which the originality criterion punishes. The winner stacks theft, evidence-planting, and a gentle close in one escalating sequence, and its punchline — "like that made it a secret" — is undercut by the fridge posting it to the whole family, so the premise itself delivers the final laugh.
