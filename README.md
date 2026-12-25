# A Sneeze Is a Guest

[![make.fun · u-bryanphan-funniest-one-line-world-prediction-for-183889e0](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![rank](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/junod1908/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/rank.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![reward](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/junod1908/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/reward.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-funniest-one-line-world-prediction-for-183889e0)

A one-line world prediction for the make.fun bounty
[u-bryanphan-funniest-one-line-world-prediction-for-183889e0](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0).

## The line

> By 2030, my landlord's presence sensor bills me $22 every time I sneeze, because the lease counts a sneeze as an unregistered guest.

132 characters, within the 1–180 character limit, on a single line.

## How it works

`main.py` holds the prediction as a constant, asserts that it is 1–180
characters long and contains no newline, creates `/output` if needed, and
writes the line plus a trailing newline to `/output/entry.txt`.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
