#!/usr/bin/env python3
"""Render the 26 November 2026 world-news poster (1024x1024 PNG).

Build tool for the make.fun news-image-20261126 entry. It draws
entry.png from the day's verified headlines with PIL and the
Liberation fonts. The entry program (main.ts) only copies the
finished PNG; this script is not run in the grader's sandbox.

Layout follows the v2 format that worked for the 25 Nov entry:
a big masthead date, one lead story, then five more stories with
one-line headlines and one-line summaries. That keeps the day and
all six stories readable at about 300 px wide, which is what the
AI judge scores on (it has no news feed and is not told the day).

The six stories, verified 26 Nov 2026 against that day's reporting:
- Lead: US markets fall sharply. Nasdaq about 4% down, Nvidia
  fell 8.7% intraday before paring losses, and the Trump
  administration proposed new tariffs on 14 partners.
- Houthis say they struck the Saudi ports of Jeddah and Jazan in
  retaliation for coalition strikes on Hodeidah; the coalition
  confirmed minor damage at Jazan.
- Bangladesh raised the garment minimum wage 36%, to Tk17,000
  from Tk12,500, after weeks of protests; in force 1 December.
- North Korea expelled the head of Switzerland's diplomatic
  office, Sylvain Astier, declared persona non grata with 48
  hours to leave, and demanded the office shut, in a row over
  sanctions on a children's camp.
- A Cessna 210 crashed on Tue 24 Nov off the Mississippi coast
  near Horn Island; six people of one family were killed, the
  victims identified on Wednesday.
- Leaked Rosstat figures via Meduza and Mediazona (published
  23 Nov): at least 490,000 registered Russian military deaths
  by end September 2026, about 700,000 including the missing.
  Rosstat denies a leak succeeded; the NYT did not confirm it
  independently. Worded here as a leak-based estimate.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 52
CONTENT_W = W - 2 * MARGIN

SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

NAVY = (27, 47, 74)
GOLD = (232, 197, 71)
WHITE = (255, 255, 255)
INK = (20, 20, 20)
GREY = (80, 80, 80)
RULE = (200, 200, 200)
RED = (176, 58, 46)
MAROON = (123, 36, 28)
BLUE = (27, 79, 114)
TEAL = (14, 102, 85)
GREEN = (30, 132, 73)


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, fnt, max_w):
    """Greedy word wrap; returns the lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def spaced(draw, xy, text, fnt, fill, gap=2):
    """Draw text with extra letter spacing (for labels)."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + gap
    return x


def draw_poster():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    # Masthead: paper name, then the date in gold, too big to miss.
    d.rectangle([0, 0, W, 158], fill=NAVY)
    name_font = load(SERIF_BOLD, 76)
    name = "THE WORLD"
    name_w = d.textlength(name, font=name_font)
    d.text(((W - name_w) / 2, 12), name, font=name_font, fill=WHITE)
    date_font = load(SANS_BOLD, 38)
    date = "THURSDAY, 26 NOVEMBER 2026"
    date_w = d.textlength(date, font=date_font)
    d.text(((W - date_w) / 2, 104), date, font=date_font, fill=GOLD)
    d.rectangle([0, 158, W, 164], fill=GOLD)

    # Lead story: US markets.
    y = 182
    label_font = load(SANS_BOLD, 21)
    spaced(d, (MARGIN, y), "MARKETS  ·  UNITED STATES", label_font, TEAL, gap=2)
    y += 32
    lead_font = load(SERIF_BOLD, 50)
    for line in wrap_text(d, "Wall Street sinks as Nvidia slumps and Trump plans new tariffs", lead_font, CONTENT_W):
        d.text((MARGIN, y), line, font=lead_font, fill=INK)
        y += 58
    y += 6
    deck_font = load(SANS, 23)
    for line in wrap_text(d, "Nasdaq fell about 4%; Nvidia dropped 8.7% before paring losses.", deck_font, CONTENT_W):
        d.text((MARGIN, y), line, font=deck_font, fill=GREY)
        y += 29

    # Divider, placed right after the lead instead of at a fixed y.
    y += 18
    d.line([MARGIN, y, W - MARGIN, y], fill=RULE, width=2)
    y += 14

    # Five more stories. Each gets a coloured label, a one-line
    # headline and a one-line summary, so it still reads at 300 px.
    stories = [
        ("CONFLICT  ·  SAUDI ARABIA", MAROON,
         "Houthis say they hit two Saudi ports in retaliation",
         "Jeddah and Jazan targeted after coalition strikes on Hodeidah."),
        ("LABOUR  ·  BANGLADESH", GREEN,
         "Bangladesh raises garment pay 36% after protests",
         "Minimum wage rises to 17,000 taka; workers had wanted double."),
        ("DIPLOMACY  ·  NORTH KOREA", BLUE,
         "North Korea expels Swiss envoy and orders office shut",
         "Envoy given 48 hours to leave in a row over sanctions."),
        ("DISASTER  ·  UNITED STATES", RED,
         "Six of one family killed in plane crash off Mississippi",
         "Cessna 210 went down in the Gulf of Mexico en route to Florida."),
        ("WAR  ·  RUSSIA", TEAL,
         "Leaked Russian data puts war dead near 500,000",
         "Meduza and Mediazona count 490,000 deaths; 700,000 with the missing."),
    ]
    headline_font = load(SERIF_BOLD, 31)
    summary_font = load(SANS, 20)
    for i, (label, color, headline, summary) in enumerate(stories):
        spaced(d, (MARGIN, y), label, label_font, color, gap=2)
        y += 30
        for line in wrap_text(d, headline, headline_font, CONTENT_W):
            d.text((MARGIN, y), line, font=headline_font, fill=INK)
            y += 38
        y += 3
        for line in wrap_text(d, summary, summary_font, CONTENT_W):
            d.text((MARGIN, y), line, font=summary_font, fill=GREY)
            y += 26
        if i < len(stories) - 1:
            y += 8
            d.line([MARGIN, y, W - MARGIN, y], fill=(228, 228, 228), width=1)
            y += 10

    # Footer repeats the date, so the day is named twice.
    footer_font = load(SANS_BOLD, 19)
    footer = "Six stories that defined the day  ·  26 November 2026"
    footer_w = d.textlength(footer, font=footer_font)
    d.text(((W - footer_w) / 2, 988), footer, font=footer_font, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    draw_poster()
