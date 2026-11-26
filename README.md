# newsimg26 — Sum up 26 November 2026's world news in one image

Entry for the make.fun bounty `news-image-20261126` ($100; 1st $20,
2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20). The program writes
one image, `entry.png`, that sums up Thursday 26 November 2026 in
six stories. An AI judge (z-ai/glm-5.3-flash) compares the images
two at a time; it has no news feed and is not told which day the
contest is about, so the image itself has to name the day and make
each story readable.

## The image

A 1024×1024 newspaper front page, drawn with Python PIL and the
Liberation fonts by `draw_poster.py`:

- Navy masthead `THE WORLD`, with the date in gold underneath:
  **THURSDAY, 26 NOVEMBER 2026** (38 px, the largest date on the
  page). The footer repeats the date, so the day is named twice.
- Lead story: US markets fall — Nasdaq about 4% down, Nvidia fell
  8.7% intraday before paring losses, and the Trump administration
  proposed new tariffs on 14 partners.
- Five more stories, each with a coloured category label, a
  one-line headline and a one-line summary:
  1. Houthis say they hit two Saudi ports in retaliation
     (Jeddah and Jazan, after coalition strikes on Hodeidah).
  2. Bangladesh raises garment pay 36% after protests
     (minimum wage to 17,000 taka; workers had wanted double).
  3. North Korea expels Swiss envoy and orders office shut
     (envoy given 48 hours to leave, in a row over sanctions).
  4. Six of one family killed in plane crash off Mississippi
     (Cessna 210 down in the Gulf of Mexico en route to Florida).
  5. Leaked Russian data puts war dead near 500,000
     (Meduza and Mediazona count 490,000 deaths; 700,000 with
     the missing).

The layout is the v2 format from the 25 November entry: the date
is bigger, every headline is bigger (31–52 px), and every summary
is a single short line. That matters because the judge scores
"legible at about 300 px" and "it reads" — at 300 px wide the
masthead, the date, the lead headline and all five story
headlines stay readable, so a viewer who missed the day can still
tell what happened from the image alone. A 300 px preview is in
`entry-300.png` (reference only; the entry is `entry.png`).

## Sources and verification

Each story was cross-checked against that day's reporting before
it went on the poster (26 Nov 2026 morning, WIB):

- Markets / Nvidia / tariffs: Reuters via Kitco, Fast Company,
  LA Post (25 Nov 2026).
- Houthi strikes on Jeddah and Jazan: DailyFoxNews / live blogs
  (25 Nov 2026); the coalition confirmed minor damage at Jazan.
- Bangladesh garment wage: AP (25 Nov 2026) — 36% rise to
  Tk17,000 from Tk12,500, effective 1 December.
- North Korea expelling the Swiss envoy: Reuters (25 Nov 2026).
  One envoy (Sylvain Astier), not several.
- Cessna 210 crash: AP / The Times (25 Nov 2026) — crashed
  Tue 24 Nov off the Mississippi coast (Horn Island); six of
  one family killed, victims identified on Wednesday.
- Russian war dead: leaked Rosstat data via Meduza / Mediazona
  (published 23 Nov 2026) — at least 490,000 registered deaths
  by end September 2026, about 700,000 including the missing.
  Rosstat denies a leak succeeded; the NYT did not confirm it
  independently. The poster words it as a leak-based estimate,
  not an official fact.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png`
from the repository to `$MAKEFUN_OUTPUT_DIR/entry.png`. It reads
nothing else and uses no network, so the grader's two runs write
the same bytes. Verified locally: two runs produce byte-identical
output, and the output matches the repository's `entry.png`.

`entry.png` is 1024×1024, 123,992 bytes (under the 1 MiB limit).
`draw_poster.py` is the build tool that rendered it; it is not
run by the entry program.

## Build

```sh
python3 draw_poster.py          # renders entry.png (and entry-300.png)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
cmp out/entry.png entry.png     # must match
```

## License

MIT — see `LICENSE`.
