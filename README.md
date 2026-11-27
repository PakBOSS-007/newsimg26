# newsimg26 — Sum up 26 November 2026's world news in one image

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/PakBOSS-007/newsimg26/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/PakBOSS-007/newsimg26/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

Entry for the [make.fun](https://make.fun/bounty/news-image-20261126) bounty `news-image-20261126` ($100; 1st $20,
2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20). The program writes
one image, `entry.png`, that sums up Thursday 26 November 2026 in
36 stories. An AI judge (z-ai/glm-5.3-flash) compares the images
two at a time; it has no news feed and is not told which day the
contest is about, so the image itself has to name the day and make
each story readable.

## The image — v3

A 1024×1024 newspaper front page, drawn with Python PIL and the
Liberation fonts by `draw_poster.py`. v3 rebuilds the poster after
studying the contest's current top-1 entry ("Hopeful Palette" by
gua, judge 991711, 12-0-0). What wins is breadth and verification,
not a clean thin layout — so v3 follows that pattern:

- Navy masthead `THE WORLD IN ONE DAY`, with **36 STORIES ·
  EIGHT REGIONS · ALL FROM THURSDAY 26 NOVEMBER 2026**.
- Giant date headline: **Thursday 26 November 2026** (56 px).
- A ticker line with the three biggest stories, and a strip of
  six big numbers (~1m without power, 2 Italians killed,
  €1.6tn EU budget, 12,000+ Ebola cases, 31 dead in Giza, 3.25%
  Bank of Korea rate).
- Region chips with story counts (Europe 10, Middle East 9,
  Africa 5, N. America 4, East Asia 3, SE Asia 3, South Asia 1,
  Latin America 1).
- A UTC timeline strip with six dated events from 00:52 to 19:21.
- 13 illustrated panels (3 large + 5 + 5), each with a small
  scene drawn in code, a region label, a source-status badge
  (CONFIRMED / OFFICIAL / CLAIM), a headline and a one-line
  summary. The lead is the Thanksgiving storm that left nearly
  a million Americans without power.
- A world map with numbered pins for the 13 panels, coloured by
  region, and a numbered list of **23 more stories** beside it.
- A DATE CHECK box: every story happened or was first reported
  on Thursday 26 November 2026, read to 24:00 UTC. It flags the
  two edge cases: the Macy's postponement was decided on 25 Nov
  and the Giza crash was 25 Nov.
- A sources footer (AP, BBC, Reuters, Al Jazeera, DW, Euronews,
  Guardian, SCMP, KCNA, Tasnim, NPR, Sky, CNA).

At 300 px wide the date, the big numbers and the panel headlines
stay readable, so a viewer who missed the day can still tell what
happened from the image alone.

## Sources and verification

The 36 stories come from a 30-story verified roundup for
26 November 2026 (dailysummaryof, 59 sources), plus four stories
cross-checked separately and two market numbers:

- Roundup stories (first reported 26 Nov, UTC times on the
  poster): Jazan refinery hit, Guinea-Bissau elections delayed,
  NATO AWACS over Poland, Kurdish protests in Iraq, Gaza
  ceasefire talks, Russian strikes on Ukraine, Depardieu trial,
  Kuwait drone deaths, Israel's Gaza threat, tankers hit mines
  near Khasab, Ibiza tanker sinking, Myanmar ICJ refusal, Kenya
  Ebola-site ruling, Zaporizhia drone attack, Bangkok oil depot
  blast, UK-EU treaty texts, Indonesia gold-mine flood, Iraq
  sentences for IS members, EU budget clash, Brazil/China on
  US tariffs, UK sanctions on Houthis, Kim's tactical nukes,
  Ukraine airbase strike, Puerto Rico power contract, Giza
  tanker fire, Macy's parade postponement, ISIL attack in
  Hasakah, Spain snap vote, Zambia protest ban, Sanaa blast.
- Cross-checked separately: Bangladesh raises garment pay 36%
  after protests (AP); North Korea expels Swiss envoy and
  orders office shut (Reuters); six of one family killed in a
  plane crash off Mississippi (AP); Bank of Korea lifts rate
  to 3.25%.
- Market numbers: Nasdaq fell about 4% and Nvidia dropped
  8.7% intraday (Reuters via Kitco, Fast Company); Congo Ebola
  outbreak passes 12,000 cases.
- Dropped from the earlier v2 poster: the leaked Russian war
  dead estimate (Meduza/Mediazona, published 23 Nov) — it was
  not first reported on 26 Nov, so it does not belong on a
  one-day poster.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png`
from the repository to `$MAKEFUN_OUTPUT_DIR/entry.png`. It reads
nothing else and uses no network, so the grader's two runs write
the same bytes. Verified locally: two runs produce byte-identical
output, and the output matches the repository's `entry.png`.

`entry.png` is 1024×1024, 182,898 bytes (under the 1 MiB limit).
`draw_poster.py` is the build tool that rendered it; it is not
run by the entry program.

## Build

```sh
python3 draw_poster.py          # renders entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
cmp out/entry.png entry.png     # must match
```

## License

MIT — see `LICENSE`.

Referral code: yacq0m6m
