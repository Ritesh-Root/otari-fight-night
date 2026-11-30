# Fight card: Otari Fight Night

**route-3b-dropall** beat the stock team by **+33.3 points**: net repair 94.6% vs 61.3% on 50 rows (57 messy, 93 problems), preset `medium`. Generated 2026-11-30T07:20:28+00:00.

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
| Net repair | 61.3% | **94.6%** (+33.3) |
| Problems fixed | 63 / 93 | 91 / 93 |
| Clean cells broken | 6 | 3 |
| Cells exactly right (reference) | 85.6% | 98.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 41 | 45 |
| Request seconds (including failures) | 693.8 | 1926.1 |
| Requests | 12 | 95 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 31.8 | 49.0 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.2%, vendor 52.6%, amount 95.5%, category 41.4%, note 83.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 95.5%, category 96.6%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 95 |
| Errors | 0 | 0 |
| Prompt tokens | 17517 | 53690 |
| Completion tokens | 6803 | 19151 |
| Avg gateway latency (ms) | 57780 | 20244 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 2 | 2 | 8.5 | 0 | 0 |
| amount | qwen2.5:3b | 14 | 55 | 255.2 | 0 | 0 |
| date | qwen2.5:3b | 14 | 55 | 297.5 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:3b | 1 | 1 | 10.9 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:3b | 1 | 1 | 10.6 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:3b | 1 | 1 | 11.0 | 0 | 0 |
| vendor_taco_lane | qwen2.5:3b | 1 | 2 | 15.7 | 0 | 0 |
| vendor_noodle_house | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_metro_transit | qwen2.5:3b | 1 | 3 | 19.8 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:3b | 1 | 5 | 29.7 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:3b | 1 | 4 | 25.9 | 0 | 0 |
| vendor_northside_power | qwen2.5:3b | 1 | 3 | 20.7 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_fiber_net | qwen2.5:3b | 1 | 4 | 24.7 | 0 | 0 |
| vendor_metro_gas | qwen2.5:3b | 1 | 1 | 10.2 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:3b | 1 | 2 | 17.0 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:3b | 1 | 3 | 21.1 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:3b | 1 | 1 | 11.1 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:3b | 1 | 1 | 10.9 | 0 | 0 |
| vendor_game_den | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:3b | 1 | 2 | 15.8 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:3b | 1 | 1 | 10.9 | 0 | 0 |
| vendor_summit_dental | qwen2.5:3b | 1 | 1 | 10.9 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:3b | 1 | 2 | 15.7 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:3b | 1 | 3 | 21.5 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:3b | 1 | 2 | 16.1 | 0 | 0 |
| vendor_desk_depot | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_print_hub | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_cable_depot | qwen2.5:3b | 2 | 7 | 40.9 | 0 | 0 |
| vendor_fix | qwen2.5:3b | 1 | 1 | 12.0 | 0 | 0 |
| category_groceries | qwen2.5:3b | 1 | 4 | 26.0 | 0 | 0 |
| category_dining | qwen2.5:3b | 1 | 3 | 20.7 | 0 | 0 |
| category_transport | qwen2.5:3b | 3 | 14 | 74.9 | 0 | 0 |
| category_utilities | qwen2.5:3b | 2 | 8 | 45.4 | 0 | 0 |
| category_rent | qwen2.5:3b | 1 | 5 | 31.4 | 0 | 0 |
| category_entertainment | qwen2.5:3b | 1 | 4 | 26.9 | 0 | 0 |
| category_health | qwen2.5:3b | 2 | 7 | 41.7 | 0 | 0 |
| category_office | qwen2.5:3b | 2 | 10 | 56.1 | 0 | 0 |
| category_fix | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| note_blank | qwen2.5:3b | 4 | 18 | 92.4 | 0 | 0 |
| note_monthly | qwen2.5:3b | 1 | 5 | 29.8 | 0 | 0 |
| note_reimbursable | qwen2.5:3b | 2 | 6 | 38.3 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:3b | 1 | 4 | 25.8 | 0 | 0 |
| note_receipt_attached | qwen2.5:3b | 1 | 4 | 25.3 | 0 | 0 |
| note_paid_by_card | qwen2.5:3b | 2 | 8 | 46.8 | 0 | 0 |
| note_auto_pay | qwen2.5:3b | 2 | 7 | 40.8 | 0 | 0 |
| note_gift | qwen2.5:3b | 1 | 3 | 19.7 | 0 | 0 |
| dedup | qwen2.5:3b | 11 | 55 | 296.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 410 | 78 | 0.7% | 0.4% | ollama: 2 |
| amount | 8823 | 2791 | 15.9% | 13.3% | ollama: 14 |
| date | 11108 | 3249 | 19.7% | 15.4% | ollama: 14 |
| vendor_whole_harvest_market | 391 | 57 | 0.6% | 0.6% | ollama: 1 |
| vendor_corner_grocer | 389 | 62 | 0.6% | 0.6% | ollama: 1 |
| vendor_fresh_fields | 375 | 60 | 0.6% | 0.6% | ollama: 1 |
| vendor_daily_pantry | 384 | 60 | 0.6% | 0.5% | ollama: 1 |
| vendor_blue_fork_bistro | 403 | 58 | 0.6% | 0.6% | ollama: 1 |
| vendor_taco_lane | 444 | 119 | 0.8% | 0.8% | ollama: 1 |
| vendor_noodle_house | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_sunrise_diner | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_metro_transit | 488 | 165 | 0.9% | 1.0% | ollama: 1 |
| vendor_city_cab_co | 385 | 59 | 0.6% | 0.6% | ollama: 1 |
| vendor_rapid_rail | 609 | 272 | 1.2% | 1.5% | ollama: 1 |
| vendor_blue_line_scooters | 576 | 232 | 1.1% | 1.3% | ollama: 1 |
| vendor_northside_power | 507 | 178 | 0.9% | 1.1% | ollama: 1 |
| vendor_clearwater_utility | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_fiber_net | 554 | 215 | 1.1% | 1.3% | ollama: 1 |
| vendor_metro_gas | 371 | 56 | 0.6% | 0.5% | ollama: 1 |
| vendor_maple_court_apartments | 467 | 128 | 0.8% | 0.9% | ollama: 1 |
| vendor_riverside_lofts | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_oak_street_property | 504 | 180 | 0.9% | 1.1% | ollama: 1 |
| vendor_starlight_cinema | 391 | 63 | 0.6% | 0.6% | ollama: 1 |
| vendor_vinyl_vault | 385 | 61 | 0.6% | 0.6% | ollama: 1 |
| vendor_game_den | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_riverside_theater | 453 | 121 | 0.8% | 0.8% | ollama: 1 |
| vendor_greenleaf_pharmacy | 390 | 60 | 0.6% | 0.6% | ollama: 1 |
| vendor_summit_dental | 389 | 63 | 0.6% | 0.6% | ollama: 1 |
| vendor_wellness_clinic | 446 | 118 | 0.8% | 0.8% | ollama: 1 |
| vendor_clear_vision_optics | 519 | 185 | 1.0% | 1.1% | ollama: 1 |
| vendor_paper_trail_supply | 454 | 124 | 0.8% | 0.8% | ollama: 1 |
| vendor_desk_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_print_hub | 375 | 61 | 0.6% | 0.6% | ollama: 1 |
| vendor_cable_depot | 1046 | 417 | 2.0% | 2.1% | ollama: 2 |
| vendor_fix | 425 | 66 | 0.7% | 0.6% | ollama: 1 |
| category_groceries | 585 | 230 | 1.1% | 1.3% | ollama: 1 |
| category_dining | 527 | 175 | 1.0% | 1.1% | ollama: 1 |
| category_transport | 1813 | 794 | 3.6% | 3.9% | ollama: 3 |
| category_utilities | 1146 | 460 | 2.2% | 2.4% | ollama: 2 |
| category_rent | 643 | 298 | 1.3% | 1.6% | ollama: 1 |
| category_entertainment | 590 | 241 | 1.1% | 1.4% | ollama: 1 |
| category_health | 1102 | 415 | 2.1% | 2.2% | ollama: 2 |
| category_office | 1255 | 580 | 2.5% | 2.9% | ollama: 2 |
| category_fix | 0 | 0 | 0.0% | 0.0% | n/a |
| note_blank | 2107 | 1000 | 4.3% | 4.8% | ollama: 4 |
| note_monthly | 578 | 283 | 1.2% | 1.5% | ollama: 1 |
| note_reimbursable | 1019 | 378 | 1.9% | 2.0% | ollama: 2 |
| note_shared_with_roommate | 553 | 239 | 1.1% | 1.3% | ollama: 1 |
| note_receipt_attached | 540 | 235 | 1.1% | 1.3% | ollama: 1 |
| note_paid_by_card | 1113 | 479 | 2.2% | 2.4% | ollama: 2 |
| note_auto_pay | 1016 | 409 | 2.0% | 2.1% | ollama: 2 |
| note_gift | 466 | 173 | 0.9% | 1.0% | ollama: 1 |
| dedup | 6176 | 3404 | 13.2% | 15.4% | ollama: 11 |

Most request time: **date** (15.4%). Most tokens: **date** (19.7%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 53226
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/route-3b-dropall.yml SEED=4242 PRESET=medium ROWS=50 make fight`. Messy file sha256 `8be9c6cd28d0`. Team file sha256 `3a16cc58a9f1`, stock `13571dac3037`.
