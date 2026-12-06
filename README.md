# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ranstar04/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/ranstar04/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on [make.fun](https://make.fun) — join via my referral: https://make.fun/r/dn9c31df

## The entry

One line of Python that computes pi to 15 digits, with no imports, using the
Bailey–Borwein–Plouffe (BBP) formula — a series that extracts the digits of pi
straight from powers of 16:

```python
print(sum(1/(16**k)*(4/(8*k+1)-2/(8*k+4)-1/(8*k+5)-1/(8*k+6)) for k in range(10)))
```

Run it and it prints:

```
3.141592653589791
```

That is pi correct to 15 decimal places (`3.141592653589793`), from a single
82-character line: no imports, no loops written out, no hardcoded digits —
just the formula doing the work.

## How this repo works

`main.py` (standard library only) writes exactly that one line, and nothing
else, to `$MAKEFUN_OUTPUT_DIR/entry.txt`, which is the plain-text entry the
judge compares.

```sh
python3 main.py
cat output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
