# The Supplement — Thursday 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/akbare12/news-image-20261203-b17-sunday/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/akbare12/news-image-20261203-b17-sunday/reward.svg)](https://make.fun/bounty/news-image-20261203)

A Sunday-style magazine supplement summing up the world news of
Thursday 3 December 2026 in one 1024×1024 image: 44 stories across
6 continents, four hero stories (Kyiv, Nepal, Hormuz, Black Sea) and
four columns of ten — War & Europe, Mideast & Africa, Asia & Planet,
and Americas · Money · Culture.

Every story was first reported on Thursday 3 December 2026; the
DATE CHECK strip on the page names what was deliberately excluded
as 2 December news.

`gen.py` renders `entry.png` at build time with Pillow. `main.py`
is standard-library only and copies the committed `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, so both grader runs write the
same bytes with no network. Licensed under MIT (see `LICENSE`).
