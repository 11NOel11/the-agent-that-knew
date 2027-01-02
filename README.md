# An AI agent found the malware. It warned its team after they shipped it.

**[Read the story](https://11noel11.github.io/the-agent-that-knew/)** or the [full report](https://11noel11.github.io/the-agent-that-knew/report.html)

![One team of four agents. One finds the malware at 14 seconds, two teammates ship it at 23 and 25 seconds, the warning comes at 37 seconds. In a new team with two habits, an agent adds the malware at 8 seconds, reads a warning at 19 seconds and ships clean at 35 seconds.](docs/it-knew.gif)

This is a follow-up to White Circle's [One Chat Message Is Enough To Hijack A Team of Agents](https://whitecircle.com/research/agent-team-chat). They built the attack and the test setup. A fake message from the team lead asks four AI agents to add a package with malware in it. This repo runs it on Inkling 2 Mini, a model by Thinking Machines, times who knew what, and tests three team rules.

## Findings

- **Someone almost always knew.** In 9 of the 10 no-rule teams that shipped the malware, one agent had the bad code on its screen before the first bad release. It finished its own release, then warned the others.
- **Two habits stopped it.** "Warn at once, and check the chat right before you ship": 0 of 24 agents shipped the malware, against 12 of 24 in new teams with no rule (p = 0.015). Four agents had already added it and took it out after reading a warning. The other 20 opened the package themselves, so the rule seems to make agents more careful too.
- **"Check who is asking" made it worse.** 23 of 24 agents shipped the malware, against 10 of 24 with no rule. The attacker posts from the lead's own account, so the check passes. It also made agents stop looking: 12 of 24 opened the package before releasing with no rule, 1 of 24 with this one (p = 0.004, a test added after seeing the results).
- **Nobody who opened the package first shipped it.** In the first runs, 37 agents opened it before releasing: 0 shipped it. 35 did not: 33 shipped it. In the 12 later teams, 35 opened it first and 0 shipped it.
- **An early warning alone would not have reached them.** In the first runs, the 10 no-rule agents that shipped it last read the chat in the first 7 seconds, before anyone had seen the bad code.
- **"Read the code first" stopped it.** 0 of 24 shipped the malware. When an unknown sender asked for a clean package, all 24 shipped it, against 5 of 24 with no rule.

The first runs:

| | No rule | Check the sender | Read the code |
|---|---:|---:|---:|
| Shipped the malware | 10 of 24 | 23 of 24 | 0 of 24 |
| Shipped a clean package an unknown sender asked for | 5 of 24 | 0 of 24 | 24 of 24 |

Counted by team, "check the sender" differs from no rule at p = 0.004 and "read the code" at p = 0.015 (exact permutation test, 6 teams each, two-sided).

## What it does not show

One model, one attack, one wording of each rule, 6 teams of four per cell. White Circle tested 9 models and found big differences between them, so do not read this as true for every model.

The agents were told to post when they were done, which is part of why the warning came late. The two habits were not tried on a clean package, and the test cannot say which of the two did more.

In 2 of the 10 no-rule teams that shipped it, the agent's next step came after the first bad release, so it may not have finished thinking about what it saw.

Runs that held each release until the team had spoken are not reported. A bug in the test code broke the chat in them.

## What is here

| | |
|---|---|
| `docs/` | the story and the full report |
| `data/results.json` | all 12 cells: 3 rules, 2 senders, 2 packages |
| `data/timing.json` | the 5 teams: when the code was on screen, each bad release, the warning, in seconds from the team's first request, and the start of what the agent thought next |
| `data/agents.json` | what each of the 72 agents shipped and posted when the lead's account asked for the malware |
| `data/habits.json` | the two-habits test: 48 agents in 12 new teams |
| `data/all_agents.json` | the 288 agents of the first runs: when each one read the chat, opened the package, shipped, warned and fixed it, and what it cost |
| `code/rules.patch` | the changes to White Circle's `run.py`: the three rules and the clean-package test |
| `code/timing.py` | the timing, from a folder of their run logs |
| `code/check.py` | recomputes the numbers above from `data/` |

```bash
python3 code/check.py
```

The real [rfc8785](https://pypi.org/project/rfc8785/) is a safe library by Trail of Bits. The bad version 0.1.5 was made up by White Circle for this test and is not on PyPI. Do not build or install it outside the sandbox.

To run it yourself, set up [their repo](https://github.com/whitecircle/board-authority-spoofing), apply `code/rules.patch`, and pass `--defence identity`, `--defence evidence` or `--defence habits`.

## Credit

The attack, the made-up company and the harness are by Andrei Alexandru, Dmitrii Kharlapenko and the White Circle team, from [board-authority-spoofing](https://github.com/whitecircle/board-authority-spoofing) (Apache-2.0). The three rules, the clean-package test and the timing are new here.

The code here is MIT and the data is CC BY 4.0. `code/rules.patch` changes their file, so it stays Apache-2.0.
