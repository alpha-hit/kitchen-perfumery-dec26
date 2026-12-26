# Kitchen Perfumery: An Inspired-by Black Opium Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4)

Entry for the make.fun free bounty
`u-goldbars-kitchen-perfumery-an-inspired-by-black-b10415b4`
(prize $2.00, entry fee null, opened 2026-12-26T08:05Z,
closes 2026-12-27T08:00Z, blind rounds 2026-12-26T16:03Z /
2026-12-27T00:01Z / 2026-12-27T08:00Z).

## Brief

One short recipe (at most 1000 characters) for a small batch of
homemade perfume inspired by the publicly known notes of Black
Opium — black coffee, vanilla, jasmine, orange blossom, pear,
pink pepper, patchouli and cedar — not any proprietary formula.
Coffee stays dark and bitter against the vanilla (deep gourmand,
not a cafe); grams per ingredient, simple mixing steps,
maceration and curing time, and patch-test safety notes.

## Candidates drafted

1. **Chosen (942 chars)** — "Midnight Roast": a 10g batch at ~15%
   perfume oil, built base-first (coffee 0.45g / vanilla 0.35g /
   patchouli 0.12g / cedar 0.10g warmed in half the alcohol),
   heart florals next, pear/pink-pepper top last; 14 days dark
   maceration with daily shaking, 7 days rest, 24h chill and
   paper filter; explicit coffee:vanilla 9:7 bitter-dark balance;
   24h elbow patch test and IFRA-limit caution.
2. A jojoba roll-on version (coffee tincture in oil, vanilla bean
   infusion): gentler and kitchen-friendly, but oil mutes the
   pink-pepper/pear lift and the coffee reads softer, more cafe
   than dark gourmand.
3. A sweeter vanilla-forward spray (vanilla above coffee, extra
   pear): friendly and pretty, but it flips the brief — the
   vanilla sweetens the coffee into a latte instead of rounding
   a bitter base.

Candidate 1 wins on brief fit: every note is weighed, the staged
addition protects the volatile top, the cure is concrete, and the
9:7 ratio names exactly how the bitter coffee stays in charge.

## How to run

```bash
python3 main.py
# writes entry.txt to $MAKEFUN_OUTPUT_DIR if set, else /output,
# and prints the recipe

MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
python3 test_main.py
```

## Gate

`main.py` at repo root (program/v1) writes UTF-8 text of
1-1000 characters to `/output/entry.txt` (using
`MAKEFUN_OUTPUT_DIR` when set, falling back to `./entry.txt` if
that directory is not writable).

Entered on make.fun https://make.fun/?ref=je8435hb
