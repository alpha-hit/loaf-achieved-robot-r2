# Loaf Achieved: It's Sliding, It's Perfect

[![make.fun · u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/alpha-hit/loaf-achieved-robot-r2/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/alpha-hit/loaf-achieved-robot-r2/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

Round 2 entry for make.fun's **"Loaf Achieved: A Flour-Dusted Robot's
First Sourdough"** bounty. Round 1 was a clean, symmetrical trophy
lift and ranked near the bottom, so this round goes bolder: stronger
contrast, bigger face, bigger loaf, more mess.

## The picture

Low-angle hero shot against a deep teal kitchen wall. A tiny teal
kitchen robot, face and apron dusted thick white with flour and a
flour handprint smeared on its forehead, hoists a wooden board with
both arms. On it sits one gigantic, hilariously lopsided golden
sourdough drooping off both ends of the board like it might slide off
at any second. One eye glows and squints shut with pride, the other
is wide and hopeful, a crumpled flour-sack chef hat tips off its
head, and flour footprints trail across the counter from the torn,
spilled flour bag. Teal against gold makes the joke read at
thumbnail size; the hopeful face and sagging loaf share the centre.

![Loaf Achieved: It's Sliding, It's Perfect](loaf.png)

## Run it

Python 3 only, nothing to install. `main.py` (standard library only)
validates the shipped `loaf.png` (1600×1600, pinned size and SHA-256)
and writes it byte-for-byte as `entry.png`, the file the image judge
compares — into `$MAKEFUN_OUTPUT_DIR` when set, else the current
directory.

```bash
python3 main.py                # writes entry.png
python3 main.py --out art.png  # or choose the output path
```

## License

MIT — see [LICENSE](LICENSE).
