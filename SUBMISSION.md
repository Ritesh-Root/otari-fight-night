# Submission

Your email address goes in the DoraHacks form, not here: this file is public.

## 1. Fight card

The same `team.yml` (team sha `c17cc91a9169`, commit `bcd6cf0`) on five seeds, each a full
`make fight` at `ROWS=50 PRESET=medium`:

| Seed | Yours | Stock | Delta | Problems fixed | Clean cells broken | Duplicates kept | Seconds (stock) | Card |
|---|---|---|---|---|---|---|---|---|
| 12345 | **100.0%** | 44.4% | **+55.6** | 81 / 81 | 0 | 0 | 1837 (691) | `cards/seed-12345.md` |
| 20261120 | **97.7%** | 40.9% | **+56.8** | 86 / 88 | 0 | 1 | 2765 (1019) | `cards/seed-20261120.md` |
| 20261128 | **92.4%** | 57.1% | **+35.3** | 97 / 105 | 0 | 1 | 1335 (499) | `cards/seed-20261128.md` |
| 4242 | **94.6%** | 51.6% | **+43.0** | 89 / 93 | 1 | 0 | 2960 (1245) | `cards/seed-4242.md` |
| 777 | **90.6%** | 63.5% | **+27.1** | 77 / 85 | 0 | 4 | 2440 (903) | `cards/seed-777.md` |
| **Mean** | **95.1%** | 51.5% | **+43.6** | | | | | |

The smallest gaps are on the seeds where stock did best (57.1% and 63.5%). On seed 20261128,
2 of the 8 misses are notes the generator blanked, which no team can recover. On seed 777, 4
duplicate sets were kept, and each one forfeits that id's repairs.

All five cards pass `make check-card`, run from a fresh clone of `mozilla-ai/otari-fight-night`.
Each one shows:
- referee commit `c90c3df` on `main`, with matching hashes
- the official stock sha `13571dac3037`
- the official `qwen2.5:3b` digest `357c53fb659c`
- 100% of requests served locally, 0 failed requests, and no answer-key flags

**Machine.** I chose not to run models on my laptop, so every fight ran on a GitHub Actions
`ubuntu-latest` runner (4 vCPU, 16 GB RAM, no GPU), via `.github/workflows/fight.yml`. Ollama, the
Otari gateway and the referee all run on that one runner, so every request is served by a local
Ollama. `TIMEOUT_SECONDS` was raised to 900, because CPU-only requests can pass the default
120 s. Seconds are CPU-runner seconds. The full card for seed 12345, verbatim:

<details>
<summary>cards/seed-12345.md</summary>

# Fight card: Otari Fight Night

**route-3b** beat the stock team by **+55.6 points**: net repair 100.0% vs 44.4% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-30T06:12:20+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Linux 7.0.0-1020-azure (x86_64)
- CPU: AMD EPYC 9V74 80-Core Processor
- RAM: 16 GB
- GPU: none detected
- Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `team.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 44.4% | **100.0%** (+55.6) |
| Problems fixed | 43 / 81 | 81 / 81 |
| Clean cells broken | 7 | 0 |
| Cells exactly right (reference) | 82.0% | 100.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 4 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 24 |
| Request seconds (including failures) | 691.2 | 1836.7 |
| Requests | 12 | 95 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 23.0 | 51.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.0%, vendor 17.6%, amount 92.3%, category 35.7%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 95 |
| Errors | 0 | 0 |
| Prompt tokens | 17515 | 53593 |
| Completion tokens | 6623 | 17898 |
| Avg gateway latency (ms) | 57473 | 19300 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 3 | 3 | 13.4 | 0 | 0 |
| amount | qwen2.5:3b | 14 | 55 | 286.4 | 0 | 0 |
| date | qwen2.5:3b | 14 | 55 | 296.4 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:3b | 1 | 3 | 20.4 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:3b | 1 | 3 | 20.2 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:3b | 1 | 4 | 25.0 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 15.6 | 0 | 0 |
| vendor_taco_lane | qwen2.5:3b | 1 | 3 | 19.7 | 0 | 0 |
| vendor_noodle_house | qwen2.5:3b | 1 | 1 | 10.5 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:3b | 1 | 1 | 10.9 | 0 | 0 |
| vendor_metro_transit | qwen2.5:3b | 1 | 3 | 19.8 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:3b | 1 | 3 | 20.4 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:3b | 1 | 1 | 10.3 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:3b | 1 | 1 | 10.9 | 0 | 0 |
| vendor_northside_power | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:3b | 1 | 3 | 20.7 | 0 | 0 |
| vendor_fiber_net | qwen2.5:3b | 1 | 1 | 10.6 | 0 | 0 |
| vendor_metro_gas | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:3b | 1 | 3 | 21.6 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:3b | 1 | 4 | 26.9 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:3b | 1 | 1 | 11.2 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:3b | 1 | 2 | 16.8 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:3b | 1 | 2 | 15.1 | 0 | 0 |
| vendor_game_den | qwen2.5:3b | 1 | 2 | 14.7 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 15.9 | 0 | 0 |
| vendor_summit_dental | qwen2.5:3b | 1 | 2 | 15.4 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:3b | 1 | 2 | 15.4 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:3b | 1 | 2 | 15.2 | 0 | 0 |
| vendor_desk_depot | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_print_hub | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_cable_depot | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_fix | qwen2.5:3b | 1 | 1 | 12.1 | 0 | 0 |
| category_groceries | qwen2.5:3b | 3 | 11 | 56.2 | 0 | 0 |
| category_dining | qwen2.5:3b | 2 | 7 | 39.8 | 0 | 0 |
| category_transport | qwen2.5:3b | 2 | 8 | 44.5 | 0 | 0 |
| category_utilities | qwen2.5:3b | 1 | 5 | 30.1 | 0 | 0 |
| category_rent | qwen2.5:3b | 2 | 8 | 47.3 | 0 | 0 |
| category_entertainment | qwen2.5:3b | 2 | 6 | 36.0 | 0 | 0 |
| category_health | qwen2.5:3b | 2 | 6 | 33.6 | 0 | 0 |
| category_office | qwen2.5:3b | 1 | 4 | 25.7 | 0 | 0 |
| category_fix | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| note_blank | qwen2.5:3b | 5 | 25 | 124.0 | 0 | 0 |
| note_monthly | qwen2.5:3b | 1 | 4 | 24.2 | 0 | 0 |
| note_reimbursable | qwen2.5:3b | 1 | 3 | 21.1 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:3b | 1 | 4 | 25.0 | 0 | 0 |
| note_receipt_attached | qwen2.5:3b | 1 | 3 | 19.9 | 0 | 0 |
| note_paid_by_card | qwen2.5:3b | 2 | 7 | 41.4 | 0 | 0 |
| note_auto_pay | qwen2.5:3b | 2 | 6 | 35.7 | 0 | 0 |
| note_gift | qwen2.5:3b | 1 | 3 | 19.9 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 11 | 23.4 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 7 | 35.0 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 8 | 33.9 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 5 | 25.2 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 8 | 18.2 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 6 | 17.4 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 6 | 26.9 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 4 | 8.9 | 0 | 0 |
| dedup_other | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 602 | 110 | 1.0% | 0.7% | ollama: 3 |
| amount | 8796 | 3209 | 16.8% | 15.6% | ollama: 14 |
| date | 11091 | 3230 | 20.0% | 16.1% | ollama: 14 |
| vendor_whole_harvest_market | 510 | 174 | 1.0% | 1.1% | ollama: 1 |
| vendor_corner_grocer | 499 | 169 | 0.9% | 1.1% | ollama: 1 |
| vendor_fresh_fields | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_daily_pantry | 551 | 227 | 1.1% | 1.4% | ollama: 1 |
| vendor_blue_fork_bistro | 459 | 119 | 0.8% | 0.9% | ollama: 1 |
| vendor_taco_lane | 493 | 168 | 0.9% | 1.1% | ollama: 1 |
| vendor_noodle_house | 384 | 57 | 0.6% | 0.6% | ollama: 1 |
| vendor_sunrise_diner | 396 | 58 | 0.6% | 0.6% | ollama: 1 |
| vendor_metro_transit | 489 | 170 | 0.9% | 1.1% | ollama: 1 |
| vendor_city_cab_co | 500 | 177 | 0.9% | 1.1% | ollama: 1 |
| vendor_rapid_rail | 381 | 56 | 0.6% | 0.6% | ollama: 1 |
| vendor_blue_line_scooters | 398 | 58 | 0.6% | 0.6% | ollama: 1 |
| vendor_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_clearwater_utility | 507 | 178 | 1.0% | 1.1% | ollama: 1 |
| vendor_fiber_net | 382 | 59 | 0.6% | 0.6% | ollama: 1 |
| vendor_metro_gas | 372 | 67 | 0.6% | 0.6% | ollama: 1 |
| vendor_maple_court_apartments | 527 | 184 | 1.0% | 1.2% | ollama: 1 |
| vendor_riverside_lofts | 589 | 243 | 1.2% | 1.5% | ollama: 1 |
| vendor_oak_street_property | 395 | 64 | 0.6% | 0.6% | ollama: 1 |
| vendor_starlight_cinema | 446 | 136 | 0.8% | 0.9% | ollama: 1 |
| vendor_vinyl_vault | 437 | 113 | 0.8% | 0.8% | ollama: 1 |
| vendor_game_den | 422 | 112 | 0.7% | 0.8% | ollama: 1 |
| vendor_riverside_theater | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_greenleaf_pharmacy | 449 | 121 | 0.8% | 0.9% | ollama: 1 |
| vendor_summit_dental | 444 | 117 | 0.8% | 0.8% | ollama: 1 |
| vendor_wellness_clinic | 447 | 118 | 0.8% | 0.8% | ollama: 1 |
| vendor_clear_vision_optics | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_paper_trail_supply | 447 | 116 | 0.8% | 0.8% | ollama: 1 |
| vendor_desk_depot | 378 | 59 | 0.6% | 0.6% | ollama: 1 |
| vendor_print_hub | 376 | 62 | 0.6% | 0.6% | ollama: 1 |
| vendor_cable_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_fix | 432 | 68 | 0.7% | 0.7% | ollama: 1 |
| category_groceries | 1683 | 571 | 3.2% | 3.1% | ollama: 3 |
| category_dining | 1103 | 397 | 2.1% | 2.2% | ollama: 2 |
| category_transport | 1135 | 457 | 2.2% | 2.4% | ollama: 2 |
| category_utilities | 629 | 287 | 1.3% | 1.6% | ollama: 1 |
| category_rent | 1168 | 487 | 2.3% | 2.6% | ollama: 2 |
| category_entertainment | 1043 | 348 | 1.9% | 2.0% | ollama: 2 |
| category_health | 1035 | 313 | 1.9% | 1.8% | ollama: 2 |
| category_office | 572 | 233 | 1.1% | 1.4% | ollama: 1 |
| category_fix | 0 | 0 | 0.0% | 0.0% | n/a |
| note_blank | 2782 | 1398 | 5.8% | 6.8% | ollama: 5 |
| note_monthly | 523 | 231 | 1.1% | 1.3% | ollama: 1 |
| note_reimbursable | 511 | 187 | 1.0% | 1.1% | ollama: 1 |
| note_shared_with_roommate | 548 | 234 | 1.1% | 1.4% | ollama: 1 |
| note_receipt_attached | 481 | 177 | 0.9% | 1.1% | ollama: 1 |
| note_paid_by_card | 1054 | 420 | 2.1% | 2.3% | ollama: 2 |
| note_auto_pay | 959 | 358 | 1.8% | 1.9% | ollama: 2 |
| note_gift | 469 | 176 | 0.9% | 1.1% | ollama: 1 |
| dedup_groceries | 888 | 163 | 1.5% | 1.3% | ollama: 1 |
| dedup_dining | 665 | 409 | 1.5% | 1.9% | ollama: 1 |
| dedup_transport | 720 | 373 | 1.5% | 1.8% | ollama: 1 |
| dedup_utilities | 555 | 292 | 1.2% | 1.4% | ollama: 1 |
| dedup_rent | 748 | 126 | 1.2% | 1.0% | ollama: 1 |
| dedup_entertainment | 608 | 94 | 1.0% | 0.9% | ollama: 1 |
| dedup_health | 615 | 306 | 1.3% | 1.5% | ollama: 1 |
| dedup_office | 500 | 62 | 0.8% | 0.5% | ollama: 1 |
| dedup_other | 0 | 0 | 0.0% | 0.0% | n/a |

Most request time: **date** (16.1%). Most tokens: **date** (20.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 53158
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `c17cc91a9169`, stock `13571dac3037`.

</details>

## 2. Team

**The split.** Amount and date are open-ended, so each gets one column-locked vote stage: a single
model, so a reply can only write that one column. Vendor, category and note are different. The
public generator (`fightnight/corrupt.py`) draws them from closed lists (31 vendors, 8
categories, 7 notes or blank) and dirties them in a few fixed ways: four casings, outer or doubled
spaces, a tab, curly quotes, a synonym, a blank. So free, exact-match `route` stages do the
lookups. There are 249 vendor keys, the vendor→category table (keyed on the cleaned vendor), and 42
note keys. Each row lands on a column-locked writer whose prompt names the one right value
(`vendor = "Game Den"`). Typos from near-duplicates fall through to one fuzzy stage per column.
Junk rows are routed out first. Dedup runs per category bucket, so copies meet in one request.
That makes 66 stages and one model.

**Credit.** Three building blocks come from Quankzx's public Jam Sesh entry
("surgical-column-lock-dedup"), which I studied before building:
- a route that sends empty-id junk to a drop stage
- single-model `vote` stages that each lock one column
- a category route, so each bucket is deduped on its own

What this entry adds:
- the vocabulary routes to fixed-value writers
- the probe and the fixes it found (ids copied exactly, no merged rows, dedup aimed at the copy
  the referee reads first, junk one row per request)
- the GitHub-runner setup
- the 1.5B-vs-3B and routing measurements below

**Which stage made the difference.** Stock runs the same `qwen2.5:3b`, so the whole delta comes
from the design and the prompts, not from model size. Most of it is in the closed-list columns.
On seed 12345, stock repaired vendor 17.6% and category 35.7%. This team repaired both 100%.

What moved the score, in order. Single fights, all `ROWS=50`. Cards are in `cards/evidence/`:

| Change | Seed 12345 | Seed 20261120 | Seed 20261128 |
|---|---|---|---|
| Same routed team, `qwen2.5:1.5b` → `qwen2.5:3b` (`cbdb8c8`) | 56.8 → 91.4 | 52.3 → 88.6 | — |
| Probe fixes: writers copy ids exactly and never merge rows; dedup marks the earlier copy; writers at batch 5 (`9b73cf2`) | 91.4 → 96.3 | 88.6 → 92.0 | 83.8 |
| Amount and date at batch 4 instead of 2 (requests 122 → 94 on seed 12345) | 96.3 → 96.3 | 92.0 → 94.3 | 83.8 → 82.9 |
| Writer examples show the generator's real messy forms; `drop_junk` one row per request (`bcd6cf0`, submitted) | 96.3 → **100.0** | 94.3 → **97.7** | 82.9 → **92.4** |

**What the probe found.** The fight log keeps tokens and seconds but not replies. So
`experiments/probe.py` (run by `.github/workflows/probe.yml`) reruns one stage through the same
Otari path, on rows rebuilt from the public generator, and prints the raw reply.
- The kit's user message asks for rows "with the same keys", so the 3B echoed whole rows. While
  echoing, it rewrote ids (a five-character id gained an extra zero, or ids were renumbered) and
  merged identical rows. The referee then could not match a single answer, so whole category
  requests came back unparsed, even though every category in them was right.
- Asked to flag every copy of a duplicate, it flagged only the later copy in 2 of 3 probed
  buckets. The referee applies an id's first answer to all its copies, so nothing dropped. The
  prompt now asks for what the model does anyway ("keep only the last copy"), aimed at the copy
  the referee reads first.
- The junk fix came from the fight log, not the probe: 3 junk rows went in and 2 answers came
  back, because two identical blank rows were merged. A TOTAL row survived and cost 5 broken
  cells. `drop_junk` now sends one row per request.

**Routing, measured by taking it out.** `experiments/locks-3b.yml` replaces the vendor, category
and note routes and their writers with one lookup-list stage per column. It keeps the junk and
dedup routes. It also differs in batch sizes: amount and date at 2, `drop_junk` at 10. It scored
93.8 and 88.6 against this team's 100.0 and 97.7. On seed 12345, all 5 of its misses are in the
routed columns: two ALL-CAPS vendors, two `Groceries`, one quoted note. On seed 20261120, 4 of
its misses are in routed columns. The rest are an amount and a date it broke at batch 2, a
blanked note, and two duplicates kept by the dedup stage that both designs use. So routing is worth about 4 to 5 cells per
seed, roughly +5 points. Most of that is clean cells it never breaks.

**Limits, honestly.**
- Dedup still misses: 6 duplicate sets were kept across 5 seeds, 4 of them on seed 777. Each one
  forfeits that id's repairs. The model also marks some unique rows, which the referee refuses:
  14 to 29 refused drops per fight, against stock's 22 to 43. A drop-all variant (every row
  `drop: true`) averaged 96.8% with no duplicates kept, but 39 to 45 refused drops. We kept the
  version that asks the model for a judgment (`cards/evidence/route-3b-dropall-*`).
- A column lock keeps a bad reply inside its own column. It doesn't stop a wrong value there: one
  date became `2026-03-19` on seed 4242.
- `note_blank` costs about 80 to 160 s per fight and fixed 1 of the 3 whitespace-only notes across
  the five seeds.

**Pound for pound.** 1.93 GB, the same weights as stock. Net repair per GB is 47 to 52, against
stock's 21 to 33. The 1.5B scored a little more per GB (57.4 and 52.8), but it beat stock by only
+22.2 and +10.3, so the 3B wins where it counts. The cost is time: 93 to 105 small requests take
about 2.4 to 2.7× stock's request seconds on the same CPU runner.

## 3. Feedback (the friction log)

*To be written by the entrant, in their own words.*

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

**What did you look for in Otari (dashboard, logs, config) and not find?**

**Would you put Otari in front of your own local models after this? Why or why not?**

## 4. Video

*Link to be added by the entrant (screen recording, up to 3 minutes, their own voice).*
