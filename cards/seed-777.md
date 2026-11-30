# Fight card: Otari Fight Night

**route-3b** beat the stock team by **+27.1 points**: net repair 90.6% vs 63.5% on 50 rows (58 messy, 85 problems), preset `medium`. Generated 2026-11-30T07:32:43+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Linux 7.0.0-1018-aws (x86_64)
- CPU: Intel(R) Xeon(R) 6975P-C
- RAM: 15 GB
- GPU: none detected
- Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `team.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 63.5% | **90.6%** (+27.1) |
| Problems fixed | 63 / 85 | 77 / 85 |
| Clean cells broken | 9 | 0 |
| Cells exactly right (reference) | 87.8% | 91.2% |
| Duplicates kept | 0 | 4 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 14 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 33 | 14 |
| Request seconds (including failures) | 903.3 | 2440.4 |
| Requests | 12 | 99 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 32.9 | 46.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.0%, vendor 47.4%, amount 100.0%, category 66.7%, note 75.0%

Repair rate per column, yours: date 84.0%, vendor 94.7%, amount 100.0%, category 91.7%, note 75.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 99 |
| Errors | 0 | 0 |
| Prompt tokens | 17581 | 56168 |
| Completion tokens | 6777 | 18498 |
| Avg gateway latency (ms) | 75262 | 24642 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 1 | 6.5 | 0 | 0 |
| amount | qwen2.5:3b | 15 | 57 | 375.1 | 0 | 0 |
| date | qwen2.5:3b | 15 | 57 | 416.6 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:3b | 1 | 1 | 10.8 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:3b | 1 | 2 | 16.5 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:3b | 1 | 3 | 25.0 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 17.6 | 0 | 0 |
| vendor_taco_lane | qwen2.5:3b | 1 | 1 | 10.8 | 0 | 0 |
| vendor_noodle_house | qwen2.5:3b | 1 | 2 | 17.5 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_metro_transit | qwen2.5:3b | 1 | 3 | 23.8 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:3b | 1 | 1 | 10.5 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:3b | 1 | 3 | 25.7 | 0 | 0 |
| vendor_northside_power | qwen2.5:3b | 1 | 1 | 10.6 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:3b | 1 | 1 | 10.8 | 0 | 0 |
| vendor_fiber_net | qwen2.5:3b | 1 | 1 | 10.7 | 0 | 0 |
| vendor_metro_gas | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:3b | 1 | 1 | 11.3 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:3b | 1 | 3 | 25.4 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:3b | 1 | 3 | 22.7 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:3b | 1 | 1 | 10.5 | 0 | 0 |
| vendor_game_den | qwen2.5:3b | 1 | 4 | 30.0 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:3b | 1 | 1 | 11.4 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 18.4 | 0 | 0 |
| vendor_summit_dental | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:3b | 1 | 2 | 17.2 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:3b | 1 | 3 | 25.1 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:3b | 1 | 2 | 17.4 | 0 | 0 |
| vendor_desk_depot | qwen2.5:3b | 1 | 1 | 10.3 | 0 | 0 |
| vendor_print_hub | qwen2.5:3b | 1 | 3 | 24.3 | 0 | 0 |
| vendor_cable_depot | qwen2.5:3b | 1 | 4 | 31.9 | 0 | 0 |
| vendor_fix | qwen2.5:3b | 2 | 4 | 35.9 | 0 | 0 |
| category_groceries | qwen2.5:3b | 2 | 7 | 53.8 | 0 | 0 |
| category_dining | qwen2.5:3b | 1 | 5 | 38.9 | 0 | 0 |
| category_transport | qwen2.5:3b | 2 | 9 | 66.5 | 0 | 0 |
| category_utilities | qwen2.5:3b | 1 | 3 | 24.9 | 0 | 0 |
| category_rent | qwen2.5:3b | 1 | 4 | 32.1 | 0 | 0 |
| category_entertainment | qwen2.5:3b | 2 | 9 | 66.2 | 0 | 0 |
| category_health | qwen2.5:3b | 2 | 8 | 61.1 | 0 | 0 |
| category_office | qwen2.5:3b | 3 | 11 | 81.6 | 0 | 0 |
| category_fix | qwen2.5:3b | 1 | 1 | 10.5 | 0 | 0 |
| note_blank | qwen2.5:3b | 3 | 15 | 104.2 | 0 | 0 |
| note_monthly | qwen2.5:3b | 1 | 2 | 19.1 | 0 | 0 |
| note_reimbursable | qwen2.5:3b | 2 | 7 | 55.0 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:3b | 1 | 2 | 19.7 | 0 | 0 |
| note_receipt_attached | qwen2.5:3b | 2 | 6 | 47.7 | 0 | 0 |
| note_paid_by_card | qwen2.5:3b | 3 | 15 | 115.2 | 0 | 0 |
| note_auto_pay | qwen2.5:3b | 2 | 6 | 47.4 | 0 | 0 |
| note_gift | qwen2.5:3b | 1 | 4 | 30.5 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 7 | 51.1 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 5 | 36.9 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 9 | 24.9 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 3 | 22.3 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 3 | 22.3 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 9 | 18.3 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 8 | 53.6 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 12 | 25.7 | 0 | 0 |
| dedup_other | qwen2.5:3b | 1 | 1 | 9.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 205 | 39 | 0.3% | 0.3% | ollama: 1 |
| amount | 9297 | 3034 | 16.5% | 15.4% | ollama: 15 |
| date | 11751 | 3333 | 20.2% | 17.1% | ollama: 15 |
| vendor_whole_harvest_market | 393 | 60 | 0.6% | 0.4% | ollama: 1 |
| vendor_corner_grocer | 389 | 62 | 0.6% | 0.4% | ollama: 1 |
| vendor_fresh_fields | 427 | 111 | 0.7% | 0.7% | ollama: 1 |
| vendor_daily_pantry | 501 | 180 | 0.9% | 1.0% | ollama: 1 |
| vendor_blue_fork_bistro | 459 | 119 | 0.8% | 0.7% | ollama: 1 |
| vendor_taco_lane | 388 | 62 | 0.6% | 0.4% | ollama: 1 |
| vendor_noodle_house | 441 | 116 | 0.7% | 0.7% | ollama: 1 |
| vendor_sunrise_diner | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_metro_transit | 488 | 171 | 0.9% | 1.0% | ollama: 1 |
| vendor_city_cab_co | 385 | 59 | 0.6% | 0.4% | ollama: 1 |
| vendor_rapid_rail | 382 | 60 | 0.6% | 0.4% | ollama: 1 |
| vendor_blue_line_scooters | 518 | 180 | 0.9% | 1.1% | ollama: 1 |
| vendor_northside_power | 387 | 59 | 0.6% | 0.4% | ollama: 1 |
| vendor_clearwater_utility | 391 | 61 | 0.6% | 0.4% | ollama: 1 |
| vendor_fiber_net | 385 | 62 | 0.6% | 0.4% | ollama: 1 |
| vendor_metro_gas | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_maple_court_apartments | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_riverside_lofts | 405 | 60 | 0.6% | 0.5% | ollama: 1 |
| vendor_oak_street_property | 510 | 180 | 0.9% | 1.0% | ollama: 1 |
| vendor_starlight_cinema | 498 | 155 | 0.9% | 0.9% | ollama: 1 |
| vendor_vinyl_vault | 382 | 57 | 0.6% | 0.4% | ollama: 1 |
| vendor_game_den | 535 | 224 | 1.0% | 1.2% | ollama: 1 |
| vendor_riverside_theater | 396 | 63 | 0.6% | 0.5% | ollama: 1 |
| vendor_greenleaf_pharmacy | 451 | 123 | 0.8% | 0.8% | ollama: 1 |
| vendor_summit_dental | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_wellness_clinic | 444 | 117 | 0.8% | 0.7% | ollama: 1 |
| vendor_clear_vision_optics | 515 | 181 | 0.9% | 1.0% | ollama: 1 |
| vendor_paper_trail_supply | 445 | 113 | 0.7% | 0.7% | ollama: 1 |
| vendor_desk_depot | 376 | 56 | 0.6% | 0.4% | ollama: 1 |
| vendor_print_hub | 489 | 178 | 0.9% | 1.0% | ollama: 1 |
| vendor_cable_depot | 563 | 238 | 1.1% | 1.3% | ollama: 1 |
| vendor_fix | 976 | 258 | 1.7% | 1.5% | ollama: 2 |
| category_groceries | 1114 | 409 | 2.0% | 2.2% | ollama: 2 |
| category_dining | 643 | 293 | 1.3% | 1.6% | ollama: 1 |
| category_transport | 1199 | 522 | 2.3% | 2.7% | ollama: 2 |
| category_utilities | 519 | 178 | 0.9% | 1.0% | ollama: 1 |
| category_rent | 577 | 237 | 1.1% | 1.3% | ollama: 1 |
| category_entertainment | 1213 | 514 | 2.3% | 2.7% | ollama: 2 |
| category_health | 1153 | 473 | 2.2% | 2.5% | ollama: 2 |
| category_office | 1661 | 640 | 3.1% | 3.3% | ollama: 3 |
| category_fix | 355 | 61 | 0.6% | 0.4% | ollama: 1 |
| note_blank | 1665 | 834 | 3.3% | 4.3% | ollama: 3 |
| note_monthly | 411 | 135 | 0.7% | 0.8% | ollama: 1 |
| note_reimbursable | 1069 | 422 | 2.0% | 2.3% | ollama: 2 |
| note_shared_with_roommate | 436 | 138 | 0.8% | 0.8% | ollama: 1 |
| note_receipt_attached | 963 | 363 | 1.8% | 2.0% | ollama: 2 |
| note_paid_by_card | 1832 | 930 | 3.7% | 4.7% | ollama: 3 |
| note_auto_pay | 962 | 363 | 1.8% | 1.9% | ollama: 2 |
| note_gift | 521 | 229 | 1.0% | 1.2% | ollama: 1 |
| dedup_groceries | 672 | 414 | 1.5% | 2.1% | ollama: 1 |
| dedup_dining | 561 | 303 | 1.2% | 1.5% | ollama: 1 |
| dedup_transport | 781 | 142 | 1.2% | 1.0% | ollama: 1 |
| dedup_utilities | 447 | 183 | 0.8% | 0.9% | ollama: 1 |
| dedup_rent | 448 | 183 | 0.8% | 0.9% | ollama: 1 |
| dedup_entertainment | 779 | 107 | 1.2% | 0.7% | ollama: 1 |
| dedup_health | 735 | 427 | 1.6% | 2.2% | ollama: 1 |
| dedup_office | 947 | 150 | 1.5% | 1.1% | ollama: 1 |
| dedup_other | 333 | 77 | 0.5% | 0.4% | ollama: 1 |

Most request time: **date** (17.1%). Most tokens: **date** (20.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 53158
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=777 PRESET=medium ROWS=50 make fight`. Messy file sha256 `435f77353445`. Team file sha256 `c17cc91a9169`, stock `13571dac3037`.
