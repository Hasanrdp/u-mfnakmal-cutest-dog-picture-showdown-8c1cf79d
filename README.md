# Butterfly Nose — Cutest Dog Picture Showdown

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/Hasanrdp/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/Hasanrdp/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

Entry for the [Cutest Dog Picture Showdown](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d) on [make.fun](https://make.fun): one AI-generated picture of a cute dog, judged head to head on cuteness, charm, composition, craft and originality.

## The picture

A fluffy golden retriever puppy at golden hour, wearing a tiny mustard
knitted scarf, with an orange butterfly resting on its nose. One clear
subject, a face that fills the frame, huge glossy eyes looking straight at
the viewer, warm soft light over a blurred pastel garden — and one small
moment of magic: the butterfly.

![Butterfly Nose — golden retriever puppy with a butterfly on its nose](dog.jpg)

## How it works

`main.py` (Python 3, standard library only, no network) copies the picture
shipped as `dog.jpg` to `/output/entry.png`, after verifying it first:

- whole JPEG, 1024×1024 pixels, 165,679 bytes — inside the gate (at most
  1 MiB, at most 1024×1024)
- SHA-256 pinned in the program and checked before and after writing

Run it:

```sh
python3 main.py
```

It prints the written file's dimensions, byte count and SHA-256, then exits
0. Any mismatch exits non-zero and writes nothing.

## Files

- `main.py` — the entry program
- `dog.jpg` — the picture (1024×1024 JPEG, generated for this entry)
- `LICENSE` — MIT
- `.makefun/owner.json` — the payout wallet that claims this entry
