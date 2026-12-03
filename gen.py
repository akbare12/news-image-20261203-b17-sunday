#!/usr/bin/env python3
"""Render the Sunday-style supplement front page for Thu 3 Dec 2026."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 240, 224)
INK = (26, 22, 20)
BURGUNDY = (110, 20, 35)
GOLD = (232, 184, 96)
CREAM = (252, 247, 235)
NAVY = (16, 28, 52)
RED = (178, 34, 34)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, text, fnt, fill, width, leading, max_lines=3):
    for line in wrap(draw, text, fnt, width)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# Four columns of ten: (tag, headline, deck). Heroes carry stories 1-4.
COLUMNS = [
    ("WAR & EUROPE", (122, 31, 43), (246, 231, 226), [
        ("05 GERMANY", "Berlin summons envoy",
         "Ambassador called in over Kyiv embassy damage; Pistorius warns."),
        ("06 DENMARK-FRANCE", "Nuclear deterrence pact",
         "Frederiksen and Macron sign an intent pact; no weapons to be stationed."),
        ("07 EUROPE", "EU tightens Russian visas",
         "New Schengen checks and security screening for Russian travellers announced."),
        ("08 UKRAINE", "60 Patriot interceptors wait",
         "Zelenskyy urges US approval, plus F-16 ammunition, as strikes continue."),
        ("09 NOBEL", "Peace chair ousted",
         "Frydnes removed in the first such shuffle in the prize's 125 years."),
        ("10 VATICAN", "Abuse review faults Church",
         "Survivors report manipulation, delay and neglect by bishops."),
        ("11 SPAIN", "Coalition talks open",
         "Conservative and right blocs explore new governing arrangements."),
        ("12 FRANCE", "Le Pen Palestine U-turn",
         "She would reverse French recognition if elected president in 2027."),
        ("13 BRITAIN", "Ransomware pay ban",
         "Public bodies barred from paying criminal ransom demands."),
        ("14 KALININGRAD", "Tape claim denied",
         "Britain and France reject an alleged Macron-Burnham exchange."),
    ]),
    ("MIDEAST & AFRICA", (15, 94, 92), (228, 240, 234), [
        ("15 GAZA", "20,000 tents flooded",
         "Winter rain swamps shelters; 67 camps hit, 4,902 families affected."),
        ("16 GAZA", "Stabilisation force in 60 days",
         "First contingent of up to 500 could deploy, its commander indicates."),
        ("17 ISRAEL", "Eisenkot back on track",
         "Six lawmakers break with Bennett, reopening a coalition path."),
        ("18 RIYADH", "Houthi debris injures 4",
         "Intercepted missile fragments fall on an office tower in the capital."),
        ("19 SYRIA", "Cleared for US arms aid",
         "Trump determination published; no package specified yet."),
        ("20 SUDAN", "UAE exit welcomed",
         "Abu Dhabi leaves the mediation group amid RSF-support accusations."),
        ("21 HORN OF AFRICA", "UN seeks $2.8bn famine aid",
         "Sudan, South Sudan and Somalia hunger worsens; funding gap grows."),
        ("22 NIGERIA", "Suspected Boko Haram attack",
         "Police report an assault on travellers in the north-east."),
        ("23 MAURITANIA", "Migrant boat sinks, 100+ feared",
         "Vessel from Senegal capsizes off the coast; rescue under way."),
        ("24 SOUTH AFRICA", "Ramaphosa presses DA ally",
         "Democratic Alliance told it must decide the coalition's future."),
    ]),
    ("ASIA & PLANET", (160, 104, 18), (247, 238, 214), [
        ("25 CHINA", "Kim ends state visit",
         "Xi talks and a Tianjin industry tour close the North Korean trip."),
        ("26 INDIA", "Parliament expansion approved",
         "Reform interacts with women's seats and a boundary redraw."),
        ("27 S. KOREA", "Ex-first lady term upheld",
         "Court keeps the five-year term in the gifts and influence case."),
        ("28 BANGLADESH", "Hasina postpones return",
         "Ex-PM delays her planned homecoming over travel difficulties."),
        ("29 VIETNAM", "State secrecy widened",
         "Major economic and corruption cases brought into its scope."),
        ("30 CHINA", "Humanoid robot rules weighed",
         "Regulators eye dependency, ethics and robot interaction."),
        ("31 INDIA", "Anthropic plans AI lab",
         "Applied lab with government and academia due in early 2027."),
        ("32 CLIMATE", "Strongest El Nino on record",
         "WMO: strongest since the 1950s, running to Mar 2027; seas +3.6C."),
        ("33 FIJI", "Drought deepens under El Nino",
         "Water shortages hit farms, infrastructure and homes."),
        ("34 FRANCE", "Hottest year: 15.0C",
         "100,000 hectares burned; heatwaves linked to nearly 8,000 deaths."),
    ]),
    ("AMERICAS · MONEY · CULTURE", (75, 46, 131), (43, 32, 64), [
        ("35 MEXICO", "Tariff relief sought from US",
         "Sheinbaum hopeful on autos and metals before the G20."),
        ("36 VENEZUELA", "Gonzalez prepares return",
         "Opposition leader set to come back from Spain."),
        ("37 VENEZUELA", "Quake rebuild put at $21.95bn",
         "UN-attributed estimate burdens a strained economy."),
        ("38 BRAZIL", "Crime groups spread",
         "Illegal mining and trafficking reach more municipalities."),
        ("39 BOLIVIA", "Ex-commander guilty over 2024",
         "Court convicts over the armed uprising attempt in La Paz."),
        ("40 WASHINGTON", "Huang faces Senate in public",
         "Nvidia chief grilled on AI chips reaching China."),
        ("41 MARKETS", "Bitcoin plunges, crypto under $2tn",
         "Encryption fears drag total market value below $2 trillion."),
        ("42 CYBER", "Big Tech and NSA: encrypt now",
         "Urgent post-quantum upgrade call to every organisation."),
        ("43 WEALTH", "Billionaires hit $19.7tn",
         "UBS figures renew the debate on wealth concentration."),
        ("44 MUSIC", "Bad Bunny tops Wrapped again",
         "Spotify's most-streamed artist for a record fifth time."),
    ]),
]


def masthead(d):
    d.rectangle([0, 0, W, 112], fill=BURGUNDY)
    d.rectangle([0, 112, W, 118], fill=GOLD)
    d.text((28, 14), "THE SUPPLEMENT", font=font(SERIF_B, 56), fill=CREAM)
    d.text((30, 80), "SUNDAY-STYLE MAGAZINE SECTION  ·  44 STORIES  ·  6 CONTINENTS",
           font=font(SANS_B, 15), fill=GOLD)
    d.text((996, 20), "THURSDAY", font=font(SANS_B, 24), fill=GOLD, anchor="ra")
    d.text((996, 50), "3 DECEMBER 2026", font=font(SERIF_B, 27), fill=CREAM, anchor="ra")


def kyiv_panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    d.ellipse([x + w - 92, y + 16, x + w - 52, y + 56], fill=(240, 230, 190))
    heights = [62, 96, 74, 118, 84, 104, 66, 92, 78, 110]
    bw = w // len(heights)
    for i, bh in enumerate(heights):
        bx = x + i * bw + 3
        d.rectangle([bx, y + h - bh, bx + bw - 6, y + h], fill=(28, 40, 68))
        for r in range(3):
            for c in range(2):
                if (i * 7 + r * 3 + c) % 3:
                    wx, wy = bx + 8 + c * 16, y + h - bh + 10 + r * 22
                    d.rectangle([wx, wy, wx + 8, wy + 11], fill=(255, 190, 84))
    cx, cy = x + 150, y + 52
    for dx, dy in [(0, -34), (26, -22), (34, 4), (20, 28), (-8, 34), (-30, 16), (-34, -12), (-18, -30)]:
        d.line([cx, cy, cx + dx, cy + dy], fill=(255, 122, 40), width=5)
    d.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], fill=(255, 160, 40))
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 220, 120))


def heroes(d):
    x, y, w = 28, 130, 492
    kyiv_panel(d, x, y, w, 138)
    d.text((x, y + 146), "1 · UKRAINE · WAR", font=font(SANS_B, 14), fill=RED)
    d.text((x, y + 164), "Kyiv mall strike kills 4", font=font(SERIF_B, 34), fill=INK)
    block(d, x, y + 206,
          "Obolon mall roof hit this morning, the mayor confirms; 7 wounded. "
          "A third day of strikes on the capital.",
          font(SERIF_I, 16), (70, 60, 52), w - 6, 20, 2)
    rows = [
        ("5,366", "2 · NEPAL · EMERGENCY", "Nepal toll reaches 5,366",
         "3,915 missing declared dead, incl. 623 foreigners; families can now claim support.", RED),
        ("TANKER", "3 · HORMUZ · ENERGY", "Tanker burns after mine strike",
         "IRGC Navy says it exploded leaving via the southern route under US air cover.", (15, 94, 92)),
        ("2", "4 · BLACK SEA · WAR", "2 cargo ships struck",
         "Russia says both carried weapons south-west of Odesa overnight; crews evacuated.", NAVY),
    ]
    rx, rw, ry = 544, 452, 130
    for big, tag, head, deck, colour in rows:
        d.rectangle([rx, ry, rx + 10, ry + 72], fill=colour)
        d.text((rx + 22, ry + 2), big,
               font=font(SERIF_B, 44 if len(big) < 3 else 34 if len(big) < 6 else 27),
               fill=colour)
        tx = rx + 148
        d.text((tx, ry), tag, font=font(SANS_B, 12.5), fill=colour)
        d.text((tx, ry + 16), head, font=font(SERIF_B, 21), fill=INK)
        block(d, tx, ry + 43, deck, font(SANS, 12), (70, 60, 52), rw - 152, 15, 2)
        ry += 80
        d.line([rx, ry - 6, rx + rw, ry - 6], fill=(190, 172, 140), width=1)


def date_check(d):
    d.rectangle([28, 382, 996, 420], fill=GOLD)
    d.text((42, 390), "DATE CHECK", font=font(SANS_B, 17), fill=BURGUNDY)
    d.text((170, 391),
           "Thursday 3 Dec 2026 only — every story first reported today. "
           "Excluded as 2 Dec: the Ukraine toll of 25.",
           font=font(SANS_B, 14.5), fill=INK)


def columns(d):
    top, col_w, gap = 428, 231, 14
    for i, (title, colour, tint, stories) in enumerate(COLUMNS):
        x = 28 + i * (col_w + gap)
        d.rectangle([x, top, x + col_w, 962], fill=tint)
        d.rectangle([x, top, x + col_w, top + 24], fill=colour)
        size = 14.5 if len(title) < 22 else 12.5
        d.text((x + col_w / 2, top + 4), title, font=font(SANS_B, size),
               fill=CREAM, anchor="ma")
        y = top + 28
        dark = sum(tint) < 300
        for tag, head, deck in stories:
            d.text((x + 9, y), tag, font=font(SANS_B, 9.5),
                   fill=GOLD if dark else colour)
            y += 11
            y = block(d, x + 9, y, head, font(SANS_B, 13.5),
                      CREAM if dark else INK, col_w - 18, 14.5, 1)
            y = block(d, x + 9, y, deck, font(SANS, 10.5),
                      (214, 204, 228) if dark else (74, 64, 54),
                      col_w - 18, 12, 2)
            y += 0.5
            d.line([x + 9, y - 1, x + col_w - 9, y - 1], fill=(205, 190, 160), width=1)


def footer(d):
    d.rectangle([0, 970, W, H], fill=NAVY)
    d.text((28, 978), "KYIV 4  ·  NEPAL 5,366  ·  GAZA 20,000 TENTS  ·  HORMUZ  ·  BLACK SEA 2  ·  EL NINO RECORD",
           font=font(SANS_B, 16.5), fill=GOLD)
    d.text((28, 1000),
           "Sources: Reuters, BBC, AP, AFP, WMO, UN, UBS and official statements of the day. "
           "Claims by governments are labelled as claims.",
           font=font(SANS, 12), fill=CREAM)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    heroes(d)
    date_check(d)
    columns(d)
    footer(d)
    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
