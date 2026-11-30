# Fight card: Otari Fight Night

**route-3b-dropall** beat the stock team by **+35.3 points**: net repair 96.5% vs 61.2% on 50 rows (58 messy, 85 problems), preset `medium`. Generated 2026-11-30T07:20:50+00:00.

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
| Net repair | 61.2% | **96.5%** (+35.3) |
| Problems fixed | 57 / 85 | 82 / 85 |
| Clean cells broken | 5 | 0 |
| Cells exactly right (reference) | 86.8% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 42 |
| Request seconds (including failures) | 667.7 | 1914.5 |
| Requests | 12 | 102 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 31.7 | 50.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 84.0%, vendor 42.1%, amount 92.3%, category 54.2%, note 75.0%

Repair rate per column, yours: date 96.0%, vendor 100.0%, amount 100.0%, category 91.7%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 102 |
| Errors | 0 | 0 |
| Prompt tokens | 17588 | 57051 |
| Completion tokens | 6768 | 19754 |
| Avg gateway latency (ms) | 55635 | 18757 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 1 | 5.9 | 0 | 0 |
| amount | qwen2.5:3b | 15 | 57 | 256.3 | 0 | 0 |
| date | qwen2.5:3b | 15 | 57 | 294.9 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:3b | 1 | 1 | 10.5 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:3b | 1 | 1 | 10.5 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:3b | 1 | 2 | 14.2 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:3b | 1 | 3 | 19.9 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 15.1 | 0 | 0 |
| vendor_taco_lane | qwen2.5:3b | 1 | 1 | 10.5 | 0 | 0 |
| vendor_noodle_house | qwen2.5:3b | 1 | 2 | 14.7 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_metro_transit | qwen2.5:3b | 1 | 3 | 19.3 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:3b | 1 | 1 | 10.3 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:3b | 1 | 1 | 10.2 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:3b | 1 | 3 | 20.3 | 0 | 0 |
| vendor_northside_power | qwen2.5:3b | 1 | 1 | 10.3 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:3b | 1 | 1 | 10.6 | 0 | 0 |
| vendor_fiber_net | qwen2.5:3b | 1 | 1 | 10.4 | 0 | 0 |
| vendor_metro_gas | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:3b | 1 | 3 | 20.1 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:3b | 1 | 3 | 17.6 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:3b | 1 | 1 | 10.0 | 0 | 0 |
| vendor_game_den | qwen2.5:3b | 1 | 4 | 23.6 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:3b | 1 | 1 | 10.6 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 15.2 | 0 | 0 |
| vendor_summit_dental | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:3b | 1 | 2 | 15.9 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:3b | 1 | 3 | 20.1 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:3b | 1 | 2 | 14.6 | 0 | 0 |
| vendor_desk_depot | qwen2.5:3b | 1 | 1 | 10.0 | 0 | 0 |
| vendor_print_hub | qwen2.5:3b | 1 | 3 | 19.6 | 0 | 0 |
| vendor_cable_depot | qwen2.5:3b | 1 | 4 | 24.8 | 0 | 0 |
| vendor_fix | qwen2.5:3b | 2 | 4 | 28.4 | 0 | 0 |
| category_groceries | qwen2.5:3b | 2 | 7 | 39.8 | 0 | 0 |
| category_dining | qwen2.5:3b | 1 | 5 | 30.3 | 0 | 0 |
| category_transport | qwen2.5:3b | 2 | 9 | 48.6 | 0 | 0 |
| category_utilities | qwen2.5:3b | 1 | 3 | 20.3 | 0 | 0 |
| category_rent | qwen2.5:3b | 1 | 4 | 25.4 | 0 | 0 |
| category_entertainment | qwen2.5:3b | 2 | 9 | 48.3 | 0 | 0 |
| category_health | qwen2.5:3b | 2 | 8 | 45.0 | 0 | 0 |
| category_office | qwen2.5:3b | 3 | 11 | 58.8 | 0 | 0 |
| category_fix | qwen2.5:3b | 1 | 1 | 10.1 | 0 | 0 |
| note_blank | qwen2.5:3b | 3 | 15 | 73.4 | 0 | 0 |
| note_monthly | qwen2.5:3b | 1 | 2 | 14.3 | 0 | 0 |
| note_reimbursable | qwen2.5:3b | 2 | 7 | 40.4 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:3b | 1 | 2 | 16.6 | 0 | 0 |
| note_receipt_attached | qwen2.5:3b | 2 | 6 | 35.1 | 0 | 0 |
| note_paid_by_card | qwen2.5:3b | 3 | 15 | 77.6 | 0 | 0 |
| note_auto_pay | qwen2.5:3b | 2 | 6 | 34.9 | 0 | 0 |
| note_gift | qwen2.5:3b | 1 | 4 | 23.5 | 0 | 0 |
| dedup | qwen2.5:3b | 12 | 57 | 287.0 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 205 | 39 | 0.3% | 0.3% | ollama: 1 |
| amount | 9297 | 2902 | 15.9% | 13.4% | ollama: 15 |
| date | 11751 | 3370 | 19.7% | 15.4% | ollama: 15 |
| vendor_whole_harvest_market | 393 | 60 | 0.6% | 0.5% | ollama: 1 |
| vendor_corner_grocer | 389 | 62 | 0.6% | 0.5% | ollama: 1 |
| vendor_fresh_fields | 427 | 112 | 0.7% | 0.7% | ollama: 1 |
| vendor_daily_pantry | 501 | 180 | 0.9% | 1.0% | ollama: 1 |
| vendor_blue_fork_bistro | 459 | 119 | 0.8% | 0.8% | ollama: 1 |
| vendor_taco_lane | 388 | 62 | 0.6% | 0.5% | ollama: 1 |
| vendor_noodle_house | 441 | 116 | 0.7% | 0.8% | ollama: 1 |
| vendor_sunrise_diner | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_metro_transit | 488 | 171 | 0.9% | 1.0% | ollama: 1 |
| vendor_city_cab_co | 385 | 59 | 0.6% | 0.5% | ollama: 1 |
| vendor_rapid_rail | 382 | 60 | 0.6% | 0.5% | ollama: 1 |
| vendor_blue_line_scooters | 518 | 180 | 0.9% | 1.1% | ollama: 1 |
| vendor_northside_power | 387 | 59 | 0.6% | 0.5% | ollama: 1 |
| vendor_clearwater_utility | 391 | 61 | 0.6% | 0.6% | ollama: 1 |
| vendor_fiber_net | 385 | 62 | 0.6% | 0.5% | ollama: 1 |
| vendor_metro_gas | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_maple_court_apartments | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_riverside_lofts | 405 | 60 | 0.6% | 0.6% | ollama: 1 |
| vendor_oak_street_property | 510 | 180 | 0.9% | 1.0% | ollama: 1 |
| vendor_starlight_cinema | 498 | 140 | 0.8% | 0.9% | ollama: 1 |
| vendor_vinyl_vault | 382 | 57 | 0.6% | 0.5% | ollama: 1 |
| vendor_game_den | 535 | 224 | 1.0% | 1.2% | ollama: 1 |
| vendor_riverside_theater | 396 | 63 | 0.6% | 0.6% | ollama: 1 |
| vendor_greenleaf_pharmacy | 451 | 121 | 0.7% | 0.8% | ollama: 1 |
| vendor_summit_dental | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_wellness_clinic | 444 | 135 | 0.8% | 0.8% | ollama: 1 |
| vendor_clear_vision_optics | 515 | 181 | 0.9% | 1.1% | ollama: 1 |
| vendor_paper_trail_supply | 445 | 112 | 0.7% | 0.8% | ollama: 1 |
| vendor_desk_depot | 376 | 56 | 0.6% | 0.5% | ollama: 1 |
| vendor_print_hub | 489 | 178 | 0.9% | 1.0% | ollama: 1 |
| vendor_cable_depot | 563 | 235 | 1.0% | 1.3% | ollama: 1 |
| vendor_fix | 976 | 276 | 1.6% | 1.5% | ollama: 2 |
| category_groceries | 1114 | 409 | 2.0% | 2.1% | ollama: 2 |
| category_dining | 643 | 293 | 1.2% | 1.6% | ollama: 1 |
| category_transport | 1199 | 522 | 2.2% | 2.5% | ollama: 2 |
| category_utilities | 519 | 178 | 0.9% | 1.1% | ollama: 1 |
| category_rent | 577 | 237 | 1.1% | 1.3% | ollama: 1 |
| category_entertainment | 1213 | 514 | 2.2% | 2.5% | ollama: 2 |
| category_health | 1153 | 473 | 2.1% | 2.4% | ollama: 2 |
| category_office | 1661 | 638 | 3.0% | 3.1% | ollama: 3 |
| category_fix | 355 | 61 | 0.5% | 0.5% | ollama: 1 |
| note_blank | 1665 | 834 | 3.3% | 3.8% | ollama: 3 |
| note_monthly | 411 | 117 | 0.7% | 0.7% | ollama: 1 |
| note_reimbursable | 1069 | 422 | 1.9% | 2.1% | ollama: 2 |
| note_shared_with_roommate | 441 | 143 | 0.8% | 0.9% | ollama: 1 |
| note_receipt_attached | 963 | 363 | 1.7% | 1.8% | ollama: 2 |
| note_paid_by_card | 1832 | 885 | 3.5% | 4.1% | ollama: 3 |
| note_auto_pay | 962 | 363 | 1.7% | 1.8% | ollama: 2 |
| note_gift | 521 | 229 | 1.0% | 1.2% | ollama: 1 |
| dedup | 6581 | 3381 | 13.0% | 15.0% | ollama: 12 |

Most request time: **date** (15.4%). Most tokens: **date** (19.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 53226
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/route-3b-dropall.yml SEED=777 PRESET=medium ROWS=50 make fight`. Messy file sha256 `435f77353445`. Team file sha256 `3a16cc58a9f1`, stock `13571dac3037`.
