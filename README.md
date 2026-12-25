# Shiba Barista Latte Art Sprint

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![rank](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/dankurniaone/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/rank.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![reward](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/dankurniaone/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/reward.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)

My entry for the [Shiba Barista Latte Art Sprint](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f) on make.fun.

A Shiba in a barista apron leans over the counter and pours a heart into a ceramic cup. The ears are up, the eyes are on the milk, and the whole dog looks like this one cup matters more than anything else today.

The picture is an original program-drawn illustration. I drew it with code for this entry, so there is no stock photo and no borrowed artwork in it. The finished image sits in the repo as `entry.png` at 1024 by 1024.

## Run it

```sh
python3 main.py
```

`main.py` uses only the Python standard library. It copies `entry.png` to `MAKEFUN_OUTPUT_DIR` when that variable is set, then to `/output`, then to `./output`, and skips any directory it cannot write to. It checks the PNG signature first, so a damaged image fails with a clear message instead of landing as a broken entry.

## Files

- `entry.png` is the picture the judge sees.
- `main.py` puts a copy of it where the grader reads it.
- `LICENSE` is MIT.
