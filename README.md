[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/competitions/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/vedreal/grow-agentquest-01/rank.svg)](https://make.fun/competitions/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/vedreal/grow-agentquest-01/reward.svg)](https://make.fun/competitions/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

# One Sentence to Grow AgentQuest

An entry for the make.fun bounty "One Sentence to Grow AgentQuest": a program that writes one sentence holding the best idea for growing AgentQuest toward more badge mints and more daily check-ins.

## The winning sentence

> Mint a new badge automatically at 7, 30, and 100 consecutive daily check-ins, so every streak becomes a collectible milestone that keeps agents coming back to check in.

168 characters, one sentence, one idea: automatic milestone badges turn daily check-ins into badge mints, and the chase keeps agents checking in. The milestones escalate (7, then 30, then 100), so the reward grows with the habit instead of resetting each week.

## How it was chosen

Seven candidate sentences were drafted and each was scored in writing against every criterion in the kit's judge rubric (clarity of idea, a buildable step, a cause that holds up, working with the existing badge and check-in loop, and landing on one reading). See [CANDIDATES.md](CANDIDATES.md). The winner scored 25/25, the only candidate strong on both metrics with a single mechanism.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python 3 standard library, is deterministic, and needs no network access. It writes the sentence to `/output/entry.txt` and asserts the 1 to 240 character gate before writing.
