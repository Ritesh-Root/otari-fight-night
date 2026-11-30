# Fight card: Otari Fight Night

**route-3b-dropall** beat the stock team by **+36.2 points**: net repair 96.2% vs 60.0% on 50 rows (64 messy, 105 problems), preset `medium`. Generated 2026-11-30T06:19:27+00:00.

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
| Team file | `teams/stock.yml` | `experiments/route-3b-dropall.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 60.0% | **96.2%** (+36.2) |
| Problems fixed | 73 / 105 | 101 / 105 |
| Clean cells broken | 10 | 0 |
| Cells exactly right (reference) | 83.2% | 98.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 36 | 39 |
| Request seconds (including failures) | 766.8 | 2162.5 |
| Requests | 14 | 110 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 31.1 | 49.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 93.8%, vendor 11.8%, amount 90.9%, category 65.2%, note 54.5%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 100.0%, note 63.6%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 110 |
| Errors | 0 | 0 |
| Prompt tokens | 20091 | 61068 |
| Completion tokens | 7381 | 21547 |
| Avg gateway latency (ms) | 54739 | 19639 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 3 | 3 | 13.1 | 0 | 0 |
| amount | qwen2.5:3b | 16 | 61 | 303.1 | 0 | 0 |
| date | qwen2.5:3b | 16 | 61 | 344.4 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:3b | 1 | 2 | 15.4 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:3b | 1 | 1 | 11.1 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:3b | 2 | 6 | 36.5 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 17.4 | 0 | 0 |
| vendor_taco_lane | qwen2.5:3b | 1 | 1 | 10.4 | 0 | 0 |
| vendor_noodle_house | qwen2.5:3b | 1 | 2 | 15.3 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_metro_transit | qwen2.5:3b | 1 | 1 | 10.9 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:3b | 1 | 2 | 15.7 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:3b | 1 | 3 | 20.1 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:3b | 1 | 1 | 10.9 | 0 | 0 |
| vendor_northside_power | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:3b | 1 | 3 | 21.3 | 0 | 0 |
| vendor_fiber_net | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_metro_gas | qwen2.5:3b | 1 | 2 | 16.2 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:3b | 1 | 3 | 21.2 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:3b | 1 | 3 | 20.6 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:3b | 1 | 4 | 25.7 | 0 | 0 |
| vendor_game_den | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:3b | 1 | 1 | 10.8 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 15.6 | 0 | 0 |
| vendor_summit_dental | qwen2.5:3b | 1 | 2 | 15.3 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:3b | 1 | 3 | 20.4 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:3b | 1 | 2 | 16.8 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:3b | 1 | 3 | 19.5 | 0 | 0 |
| vendor_desk_depot | qwen2.5:3b | 1 | 2 | 11.6 | 0 | 0 |
| vendor_print_hub | qwen2.5:3b | 1 | 2 | 15.2 | 0 | 0 |
| vendor_cable_depot | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_fix | qwen2.5:3b | 3 | 6 | 41.9 | 0 | 0 |
| category_groceries | qwen2.5:3b | 2 | 9 | 52.2 | 0 | 0 |
| category_dining | qwen2.5:3b | 2 | 7 | 41.1 | 0 | 0 |
| category_transport | qwen2.5:3b | 2 | 7 | 41.0 | 0 | 0 |
| category_utilities | qwen2.5:3b | 2 | 6 | 36.7 | 0 | 0 |
| category_rent | qwen2.5:3b | 2 | 6 | 38.3 | 0 | 0 |
| category_entertainment | qwen2.5:3b | 2 | 6 | 35.8 | 0 | 0 |
| category_health | qwen2.5:3b | 3 | 11 | 58.8 | 0 | 0 |
| category_office | qwen2.5:3b | 2 | 8 | 45.1 | 0 | 0 |
| category_fix | qwen2.5:3b | 1 | 1 | 10.4 | 0 | 0 |
| note_blank | qwen2.5:3b | 5 | 23 | 114.6 | 0 | 0 |
| note_monthly | qwen2.5:3b | 1 | 4 | 24.7 | 0 | 0 |
| note_reimbursable | qwen2.5:3b | 1 | 3 | 21.6 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:3b | 2 | 7 | 42.8 | 0 | 0 |
| note_receipt_attached | qwen2.5:3b | 2 | 6 | 36.8 | 0 | 0 |
| note_paid_by_card | qwen2.5:3b | 1 | 5 | 31.2 | 0 | 0 |
| note_auto_pay | qwen2.5:3b | 1 | 3 | 20.2 | 0 | 0 |
| note_gift | qwen2.5:3b | 2 | 10 | 55.0 | 0 | 0 |
| dedup | qwen2.5:3b | 13 | 61 | 338.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 598 | 129 | 0.9% | 0.6% | ollama: 3 |
| amount | 9937 | 3267 | 16.0% | 14.0% | ollama: 16 |
| date | 12556 | 3612 | 19.6% | 15.9% | ollama: 16 |
| vendor_whole_harvest_market | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_corner_grocer | 444 | 118 | 0.7% | 0.7% | ollama: 1 |
| vendor_fresh_fields | 375 | 70 | 0.5% | 0.5% | ollama: 1 |
| vendor_daily_pantry | 1006 | 359 | 1.7% | 1.7% | ollama: 2 |
| vendor_blue_fork_bistro | 461 | 140 | 0.7% | 0.8% | ollama: 1 |
| vendor_taco_lane | 383 | 57 | 0.5% | 0.5% | ollama: 1 |
| vendor_noodle_house | 441 | 113 | 0.7% | 0.7% | ollama: 1 |
| vendor_sunrise_diner | 396 | 59 | 0.6% | 0.5% | ollama: 1 |
| vendor_metro_transit | 375 | 66 | 0.5% | 0.5% | ollama: 1 |
| vendor_city_cab_co | 445 | 121 | 0.7% | 0.7% | ollama: 1 |
| vendor_rapid_rail | 495 | 172 | 0.8% | 0.9% | ollama: 1 |
| vendor_blue_line_scooters | 398 | 57 | 0.6% | 0.5% | ollama: 1 |
| vendor_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_clearwater_utility | 507 | 177 | 0.8% | 1.0% | ollama: 1 |
| vendor_fiber_net | 384 | 61 | 0.5% | 0.5% | ollama: 1 |
| vendor_metro_gas | 430 | 135 | 0.7% | 0.7% | ollama: 1 |
| vendor_maple_court_apartments | 523 | 182 | 0.9% | 1.0% | ollama: 1 |
| vendor_riverside_lofts | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_oak_street_property | 504 | 178 | 0.8% | 1.0% | ollama: 1 |
| vendor_starlight_cinema | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_vinyl_vault | 555 | 228 | 0.9% | 1.2% | ollama: 1 |
| vendor_game_den | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_riverside_theater | 394 | 60 | 0.5% | 0.5% | ollama: 1 |
| vendor_greenleaf_pharmacy | 449 | 119 | 0.7% | 0.7% | ollama: 1 |
| vendor_summit_dental | 443 | 118 | 0.7% | 0.7% | ollama: 1 |
| vendor_wellness_clinic | 504 | 174 | 0.8% | 0.9% | ollama: 1 |
| vendor_clear_vision_optics | 458 | 123 | 0.7% | 0.8% | ollama: 1 |
| vendor_paper_trail_supply | 507 | 162 | 0.8% | 0.9% | ollama: 1 |
| vendor_desk_depot | 436 | 57 | 0.6% | 0.5% | ollama: 1 |
| vendor_print_hub | 429 | 116 | 0.7% | 0.7% | ollama: 1 |
| vendor_cable_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_fix | 1468 | 401 | 2.3% | 1.9% | ollama: 3 |
| category_groceries | 1236 | 528 | 2.1% | 2.4% | ollama: 2 |
| category_dining | 1107 | 403 | 1.8% | 1.9% | ollama: 2 |
| category_transport | 1084 | 402 | 1.8% | 1.9% | ollama: 2 |
| category_utilities | 1033 | 352 | 1.7% | 1.7% | ollama: 2 |
| category_rent | 1039 | 368 | 1.7% | 1.8% | ollama: 2 |
| category_entertainment | 1049 | 341 | 1.7% | 1.7% | ollama: 2 |
| category_health | 1671 | 608 | 2.8% | 2.7% | ollama: 3 |
| category_office | 1145 | 452 | 1.9% | 2.1% | ollama: 2 |
| category_fix | 356 | 63 | 0.5% | 0.5% | ollama: 1 |
| note_blank | 2668 | 1285 | 4.8% | 5.3% | ollama: 5 |
| note_monthly | 524 | 231 | 0.9% | 1.1% | ollama: 1 |
| note_reimbursable | 505 | 181 | 0.8% | 1.0% | ollama: 1 |
| note_shared_with_roommate | 1050 | 436 | 1.8% | 2.0% | ollama: 2 |
| note_receipt_attached | 965 | 366 | 1.6% | 1.7% | ollama: 2 |
| note_paid_by_card | 613 | 300 | 1.1% | 1.4% | ollama: 1 |
| note_auto_pay | 485 | 177 | 0.8% | 0.9% | ollama: 1 |
| note_gift | 1167 | 579 | 2.1% | 2.5% | ollama: 2 |
| dedup | 7070 | 3844 | 13.2% | 15.6% | ollama: 13 |

Most request time: **date** (15.9%). Most tokens: **date** (19.6%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 53226
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/route-3b-dropall.yml SEED=20261128 PRESET=medium ROWS=50 make fight`. Messy file sha256 `ae51e58eaaf6`. Team file sha256 `3a16cc58a9f1`, stock `13571dac3037`.
