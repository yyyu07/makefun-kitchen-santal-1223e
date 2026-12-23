#!/usr/bin/env python3
"""DIY fragrance formula inspired by Santal 33 (first draft)."""

FORMULA = """Kitchen Santal — a DIY fragrance inspired by Santal 33
Dry, creamy sandalwood with green violet leaf, powdery iris
and a soft leather finish. Makes 10 g of perfume concentrate.
(An original home-blend interpretation, not affiliated with
or endorsed by Le Labo.)

TOP NOTES (bright, green, spicy opening)
  Cardamom essential oil               0.25 g  (2.5%)
  Violet leaf absolute, 10% in DPG     0.40 g  (4.0%)
  Bergamot FCF essential oil           0.35 g  (3.5%)

HEART NOTES (powdery iris, dry papyrus-like wood)
  Iris butter (orris), warmed to pour  0.35 g  (3.5%)
  Cypriol (nagarmotha) essential oil   0.35 g  (3.5%)
  Ambroxan                             0.70 g  (7.0%)

BASE NOTES (creamy sandalwood, cedar, soft leather)
  Sandalwood essential oil             3.60 g (36.0%)
  Virginia cedarwood essential oil     2.00 g (20.0%)
  Leather accord (IBQ-based)           0.60 g  (6.0%)
  Ethylene brassylate (soft musk)      1.40 g (14.0%)
  Total concentrate                   10.00 g (100%)

DILUTION (eau de parfum strength)
  18% concentrate + 82% perfumer's alcohol (190-proof ethanol)
  Example: 1.8 g concentrate + 8.2 g alcohol = 10 g spray.
  For a softer everyday version, dilute to 15% instead.

MIXING & MACERATION
  1. On a 0.01 g scale, weigh base notes into a clean glass
     bottle first, then heart notes, then top notes.
  2. Add the alcohol. Ambroxan and ethylene brassylate are
     crystals: stand the capped bottle in warm (not hot) water
     and swirl until fully dissolved.
  3. Cap tightly, label with the date, and macerate 3-4 weeks
     in a cool, dark place. Shake gently once a week; the
     sandalwood and leather round out noticeably after week 2.
  4. If cloudy, chill overnight and pass through a coffee
     filter. Rest one more week, then decant into a spray bottle.

SAFETY / PATCH TEST
  Patch-test first: spray a little on the inner forearm and
  wait 24 hours. Do not use if redness, itching or burning
  occurs. Avoid eyes, broken or freshly shaved skin, and do
  not ingest. Contains potential allergens (e.g. linalool and
  limonene from the natural oils); check each supplier's IFRA
  limits for your intended use, especially if pregnant or
  fragrance-sensitive. Flammable: keep away from flame and
  heat, and store out of reach of children.

TWEAK AFTER FIRST BATCH
  Brighter: +0.10 g cardamom. Drier/leathery: +0.20 g leather
  accord. Creamier: +0.40 g sandalwood, -0.40 g cedarwood.
"""


def main() -> None:
    print(FORMULA)


if __name__ == "__main__":
    main()
