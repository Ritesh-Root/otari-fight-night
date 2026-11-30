# Fight card: Otari Fight Night

**route-3b** beat the stock team by **+44.3 points**: net repair 88.6% vs 44.3% on 50 rows (63 messy, 88 problems), preset `medium`. Generated 2026-11-29T20:01:48+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Linux 7.0.0-1020-azure (x86_64)
- CPU: AMD EPYC 7763 64-Core Processor
- RAM: 16 GB
- GPU: none detected
- Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `experiments/route-3b.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 44.3% | **88.6%** (+44.3) |
| Problems fixed | 46 / 88 | 79 / 88 |
| Clean cells broken | 7 | 1 |
| Cells exactly right (reference) | 80.8% | 95.2% |
| Duplicates kept | 0 | 1 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 26 | 12 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 31 | 15 |
| Request seconds (including failures) | 1030.2 | 2651.9 |
| Requests | 14 | 110 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 23.0 | 45.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 79.2%, vendor 33.3%, amount 72.2%, category 26.3%, note 33.3%

Repair rate per column, yours: date 95.8%, vendor 95.2%, amount 100.0%, category 68.4%, note 83.3%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 110 |
| Errors | 0 | 0 |
| Prompt tokens | 19877 | 57641 |
| Completion tokens | 6912 | 19042 |
| Avg gateway latency (ms) | 73574 | 24096 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 6 | 14.5 | 0 | 0 |
| amount | qwen2.5:3b | 29 | 57 | 440.4 | 0 | 0 |
| date | qwen2.5:3b | 29 | 57 | 454.4 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:3b | 1 | 2 | 20.2 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:3b | 1 | 4 | 32.3 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:3b | 1 | 1 | 12.3 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:3b | 1 | 3 | 26.2 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 20.2 | 0 | 0 |
| vendor_taco_lane | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_noodle_house | qwen2.5:3b | 1 | 2 | 20.5 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:3b | 1 | 2 | 20.2 | 0 | 0 |
| vendor_metro_transit | qwen2.5:3b | 1 | 2 | 19.8 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:3b | 1 | 2 | 20.0 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:3b | 1 | 1 | 12.1 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:3b | 1 | 3 | 25.8 | 0 | 0 |
| vendor_northside_power | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_fiber_net | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_metro_gas | qwen2.5:3b | 1 | 1 | 12.5 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:3b | 1 | 4 | 34.7 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:3b | 1 | 1 | 13.1 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:3b | 1 | 4 | 32.4 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:3b | 1 | 2 | 20.4 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_game_den | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:3b | 1 | 3 | 27.3 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 20.8 | 0 | 0 |
| vendor_summit_dental | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:3b | 1 | 5 | 39.0 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:3b | 1 | 2 | 20.9 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:3b | 1 | 1 | 12.2 | 0 | 0 |
| vendor_desk_depot | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_print_hub | qwen2.5:3b | 1 | 1 | 12.2 | 0 | 0 |
| vendor_cable_depot | qwen2.5:3b | 1 | 4 | 31.9 | 0 | 0 |
| vendor_fix | qwen2.5:3b | 2 | 3 | 36.1 | 0 | 0 |
| category_groceries | qwen2.5:3b | 1 | 10 | 78.0 | 0 | 0 |
| category_dining | qwen2.5:3b | 1 | 6 | 46.3 | 0 | 0 |
| category_transport | qwen2.5:3b | 1 | 8 | 60.6 | 0 | 0 |
| category_utilities | qwen2.5:3b | 1 | 1 | 12.3 | 0 | 0 |
| category_rent | qwen2.5:3b | 1 | 10 | 77.5 | 0 | 0 |
| category_entertainment | qwen2.5:3b | 1 | 6 | 48.2 | 0 | 0 |
| category_health | qwen2.5:3b | 1 | 9 | 69.5 | 8 | 0 |
| category_office | qwen2.5:3b | 1 | 7 | 26.9 | 4 | 0 |
| category_fix | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| note_blank | qwen2.5:3b | 2 | 21 | 163.9 | 0 | 0 |
| note_monthly | qwen2.5:3b | 1 | 1 | 12.0 | 0 | 0 |
| note_reimbursable | qwen2.5:3b | 1 | 5 | 41.6 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:3b | 1 | 8 | 64.8 | 0 | 0 |
| note_receipt_attached | qwen2.5:3b | 1 | 5 | 39.6 | 0 | 0 |
| note_paid_by_card | qwen2.5:3b | 1 | 10 | 80.2 | 0 | 0 |
| note_auto_pay | qwen2.5:3b | 1 | 4 | 33.3 | 0 | 0 |
| note_gift | qwen2.5:3b | 1 | 3 | 24.8 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 10 | 38.1 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 6 | 44.5 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 8 | 58.8 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 1 | 8.7 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 10 | 33.0 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 6 | 46.8 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 7 | 23.8 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 6 | 43.4 | 0 | 0 |
| dedup_other | qwen2.5:3b | 1 | 3 | 22.7 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 355 | 39 | 0.5% | 0.5% | ollama: 1 |
| amount | 15007 | 3423 | 24.0% | 16.6% | ollama: 29 |
| date | 19744 | 3418 | 30.2% | 17.1% | ollama: 29 |
| vendor_whole_harvest_market | 285 | 136 | 0.5% | 0.8% | ollama: 1 |
| vendor_corner_grocer | 396 | 232 | 0.8% | 1.2% | ollama: 1 |
| vendor_fresh_fields | 220 | 71 | 0.4% | 0.5% | ollama: 1 |
| vendor_daily_pantry | 346 | 184 | 0.7% | 1.0% | ollama: 1 |
| vendor_blue_fork_bistro | 292 | 133 | 0.6% | 0.8% | ollama: 1 |
| vendor_taco_lane | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_noodle_house | 284 | 139 | 0.6% | 0.8% | ollama: 1 |
| vendor_sunrise_diner | 288 | 135 | 0.6% | 0.8% | ollama: 1 |
| vendor_metro_transit | 284 | 135 | 0.5% | 0.7% | ollama: 1 |
| vendor_city_cab_co | 281 | 135 | 0.5% | 0.8% | ollama: 1 |
| vendor_rapid_rail | 221 | 66 | 0.4% | 0.5% | ollama: 1 |
| vendor_blue_line_scooters | 348 | 177 | 0.7% | 1.0% | ollama: 1 |
| vendor_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_clearwater_utility | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_fiber_net | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_metro_gas | 217 | 69 | 0.4% | 0.5% | ollama: 1 |
| vendor_maple_court_apartments | 418 | 244 | 0.9% | 1.3% | ollama: 1 |
| vendor_riverside_lofts | 238 | 70 | 0.4% | 0.5% | ollama: 1 |
| vendor_oak_street_property | 397 | 228 | 0.8% | 1.2% | ollama: 1 |
| vendor_starlight_cinema | 287 | 139 | 0.6% | 0.8% | ollama: 1 |
| vendor_vinyl_vault | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_game_den | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_riverside_theater | 352 | 185 | 0.7% | 1.0% | ollama: 1 |
| vendor_greenleaf_pharmacy | 287 | 140 | 0.6% | 0.8% | ollama: 1 |
| vendor_summit_dental | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_wellness_clinic | 456 | 287 | 1.0% | 1.5% | ollama: 1 |
| vendor_clear_vision_optics | 297 | 141 | 0.6% | 0.8% | ollama: 1 |
| vendor_paper_trail_supply | 224 | 66 | 0.4% | 0.5% | ollama: 1 |
| vendor_desk_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_print_hub | 217 | 69 | 0.4% | 0.5% | ollama: 1 |
| vendor_cable_depot | 394 | 228 | 0.8% | 1.2% | ollama: 1 |
| vendor_fix | 915 | 206 | 1.5% | 1.4% | ollama: 2 |
| category_groceries | 738 | 586 | 1.7% | 2.9% | ollama: 1 |
| category_dining | 502 | 347 | 1.1% | 1.7% | ollama: 1 |
| category_transport | 607 | 459 | 1.4% | 2.3% | ollama: 1 |
| category_utilities | 212 | 69 | 0.4% | 0.5% | ollama: 1 |
| category_rent | 737 | 585 | 1.7% | 2.9% | ollama: 1 |
| category_entertainment | 515 | 362 | 1.1% | 1.8% | ollama: 1 |
| category_health | 672 | 524 | 1.6% | 2.6% | ollama: 1 |
| category_office | 543 | 114 | 0.9% | 1.0% | ollama: 1 |
| category_fix | 0 | 0 | 0.0% | 0.0% | n/a |
| note_blank | 1452 | 1172 | 3.4% | 6.2% | ollama: 2 |
| note_monthly | 210 | 68 | 0.4% | 0.5% | ollama: 1 |
| note_reimbursable | 470 | 303 | 1.0% | 1.6% | ollama: 1 |
| note_shared_with_roommate | 639 | 481 | 1.5% | 2.4% | ollama: 1 |
| note_receipt_attached | 447 | 291 | 1.0% | 1.5% | ollama: 1 |
| note_paid_by_card | 754 | 593 | 1.8% | 3.0% | ollama: 1 |
| note_auto_pay | 392 | 237 | 0.8% | 1.3% | ollama: 1 |
| note_gift | 322 | 173 | 0.6% | 0.9% | ollama: 1 |
| dedup_groceries | 811 | 133 | 1.2% | 1.4% | ollama: 1 |
| dedup_dining | 578 | 357 | 1.2% | 1.7% | ollama: 1 |
| dedup_transport | 685 | 472 | 1.5% | 2.2% | ollama: 1 |
| dedup_utilities | 293 | 63 | 0.5% | 0.3% | ollama: 1 |
| dedup_rent | 810 | 143 | 1.2% | 1.2% | ollama: 1 |
| dedup_entertainment | 590 | 372 | 1.3% | 1.8% | ollama: 1 |
| dedup_health | 637 | 110 | 1.0% | 0.9% | ollama: 1 |
| dedup_office | 570 | 350 | 1.2% | 1.6% | ollama: 1 |
| dedup_other | 405 | 183 | 0.8% | 0.9% | ollama: 1 |

Most request time: **date** (17.1%). Most tokens: **date** (30.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 27204
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/route-3b.yml SEED=20261120 PRESET=medium ROWS=50 make fight`. Messy file sha256 `f244b6558da5`. Team file sha256 `333d31176e1f`, stock `13571dac3037`.
