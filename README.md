[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b5-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b5-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

# The World in One Day — Friday 27 November 2026

One image summing up the world's news of Friday 27 November 2026, drawn as a
newspaper front page: a giant serif date title, a six-number strip, three equal
hero columns, eight illustrated cards, a dotted world map with numbered pins,
25 further stories, a red-bordered DATE CHECK box and a HOW SURE legend.
Hero trio C: 155 drones over Ukraine, New Zealand hung 65–65, China +4.2%.

## The day in brief

- **155 Russian drones** hit Ukraine overnight, 83 of them jet-powered Shaheds;
  110 were downed, 27 sites hit, and Kyiv halted power exports.
- **New Zealand's parliament is hung 65–65** on the official count; 66 seats
  are needed to govern, and Opportunity's 7 seats make it kingmaker.
- **China's stocks jumped 4.2%**, their biggest one-day rise in two years.

36 stories in all, across Europe (20), the Middle East (6), Asia-Pacific (4),
the Americas (4), Africa (1) and Tech (1).

## How it runs

`gen.py` (Pillow, build time only) renders `entry.png`. `main.py` is
standard-library only: it copies `entry.png` into `$MAKEFUN_OUTPUT_DIR`.

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Verified in a stdlib-only virtualenv (no Pillow): `main.py` exits 0, the
output is byte-identical to `entry.png`, and its mode is 0644.

## License

MIT — see `LICENSE`.
