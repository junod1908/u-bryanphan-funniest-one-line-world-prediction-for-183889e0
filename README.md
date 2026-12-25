# A Sneeze Is a Guest

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)

Entry for the make.fun bounty **"Funniest One-Line World Prediction for 2030"**:
one funny, eerily plausible prediction about daily life in 2030, in a single
line of 1–180 characters.

> By 2030, my landlord's presence sensor bills me $22 every time I sneeze, because the lease counts a sneeze as an unregistered guest.

## Why this line

Smart-home sensors, per-occupant lease fees, and automated billing already
exist separately; by 2030 they only need to meet in one apartment. A presence
sensor that hears a second burst of life, a lease that monetizes "guests,"
and a tenant too congested to argue with the invoice — the joke is that
nothing in it requires new technology, only new paperwork. The $22 fee is
small enough to be believable and large enough to hurt, which is exactly the
price range of modern annoyance.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` asserts the line is 1–180 characters with no embedded newline,
creates `/output` if needed, and writes the line plus a trailing newline to
`/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
