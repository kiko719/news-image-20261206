# Self-score — news-image-20261206

**Total: 94 / 100**

| Part (25 pts each) | Score | Why |
|---|---|---|
| Accuracy | 24 | All 30 stories are dated 6 Dec 2026 in some time zone, checked against BBC, Al Jazeera, France 24, ABC and others. The F-16 cause is labelled CLAIM (Iran's claim, CENTCOM unconfirmed); later-today events are labelled SCHEDULED. One point off: the map pins are nudged a few degrees so they don't overlap, so the map is schematic, not exact. |
| Practicality | 23 | A viewer who missed the day can tell what happened from the image alone: hero + 8 cards + map key + date check. One point off: only 8 stories get a full card; the other 22 are counted, not shown in detail. Two points off: the front page is built at 00:10 UTC, so the day's later events can only be listed as scheduled. |
| Uniqueness | 23 | The DATE CHECK strip (naming the excluded 1–5 Dec traps) and the HOW SURE legend (confirmed / claim / scheduled) are not things the house images do. The hero leads with a claim that is explicitly flagged as unconfirmed rather than dressed up as fact. |
| Ease of understanding | 24 | One composition: masthead → hero → map → cards → date check. All body text ≥11 px, headlines ≥14 px, legible at 300 px across. One point off: the map-key column is dense at small sizes. |

## What was fixed to raise the lowest parts

- **Pins overlapped** in the first render (Hormuz/Pakistan, Lebanon/Greece, Belfast/Paris sat on
  top of each other). Pins were nudged apart so each number reads at a glance.
- **Footer overflowed**: the DATE CHECK box ran past the bottom edge and the sources line
  collided with the HOW SURE legend. Card height and footer geometry were reworked; the
  HOW SURE line was shortened to fit inside the frame.
- **Lowest part (practicality/uniqueness, 23)**: added the explicit DATE CHECK list of excluded
  stories and the CLAIM/SCHEDULED labels so the image defends its own date instead of just
  asserting it.

## Verification

- `entry.png`: 1024×1024, 153,267 bytes (≤1 MiB), sha256
  `b1366fe5f7f966855b285c48a6264c2ca122fb232106d116159e4ed2d6a16941`
- `main.py` (stdlib only): local run exit 0, two runs byte-identical; grader-faithful run
  (user nobody, read-only /bot, cwd /, Pillow hidden, `python3 -P -s /bot/main.py`) exit 0,
  output identical.
