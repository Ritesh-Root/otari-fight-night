# Fight card: Otari Fight Night

**route-3b-b4** beat the stock team by **+53.1 points**: net repair 96.3% vs 43.2% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-30T02:49:17+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: Linux 7.0.0-1020-azure (x86_64)
- CPU: AMD EPYC 9V45 96-Core Processor
- RAM: 16 GB
- GPU: none detected
- Ollama 0.40.19, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `experiments/route-3b-b4.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 43.2% | **96.3%** (+53.1) |
| Problems fixed | 43 / 81 | 78 / 81 |
| Clean cells broken | 8 | 0 |
| Cells exactly right (reference) | 81.6% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 4 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 42 | 16 |
| Request seconds (including failures) | 465.2 | 1261.7 |
| Requests | 12 | 94 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 22.4 | 49.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.0%, vendor 23.5%, amount 84.6%, category 35.7%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 89.3%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 94 |
| Errors | 0 | 0 |
| Prompt tokens | 17515 | 49632 |
| Completion tokens | 6562 | 17875 |
| Avg gateway latency (ms) | 38754 | 13412 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 3 | 4.3 | 0 | 0 |
| amount | qwen2.5:3b | 14 | 55 | 196.9 | 0 | 0 |
| date | qwen2.5:3b | 14 | 55 | 215.3 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:3b | 1 | 3 | 13.4 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:3b | 1 | 3 | 13.1 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:3b | 1 | 4 | 17.0 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 10.8 | 0 | 0 |
| vendor_taco_lane | qwen2.5:3b | 1 | 3 | 12.9 | 0 | 0 |
| vendor_noodle_house | qwen2.5:3b | 1 | 1 | 6.7 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:3b | 1 | 1 | 6.3 | 0 | 0 |
| vendor_metro_transit | qwen2.5:3b | 1 | 3 | 10.2 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:3b | 1 | 3 | 13.6 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:3b | 1 | 1 | 6.1 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:3b | 1 | 1 | 6.6 | 0 | 0 |
| vendor_northside_power | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:3b | 1 | 3 | 13.7 | 0 | 0 |
| vendor_fiber_net | qwen2.5:3b | 1 | 1 | 6.1 | 0 | 0 |
| vendor_metro_gas | qwen2.5:3b | 1 | 1 | 6.2 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:3b | 1 | 3 | 14.1 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:3b | 1 | 4 | 17.9 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:3b | 1 | 1 | 6.5 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:3b | 1 | 2 | 10.9 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:3b | 1 | 2 | 9.9 | 0 | 0 |
| vendor_game_den | qwen2.5:3b | 1 | 2 | 9.4 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 10.0 | 0 | 0 |
| vendor_summit_dental | qwen2.5:3b | 1 | 2 | 10.0 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:3b | 1 | 2 | 9.9 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:3b | 1 | 2 | 9.7 | 0 | 0 |
| vendor_desk_depot | qwen2.5:3b | 1 | 1 | 6.0 | 0 | 0 |
| vendor_print_hub | qwen2.5:3b | 1 | 1 | 6.7 | 0 | 0 |
| vendor_cable_depot | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_fix | qwen2.5:3b | 1 | 1 | 8.1 | 0 | 0 |
| category_groceries | qwen2.5:3b | 3 | 11 | 39.2 | 0 | 0 |
| category_dining | qwen2.5:3b | 2 | 7 | 27.0 | 0 | 0 |
| category_transport | qwen2.5:3b | 2 | 8 | 30.5 | 0 | 0 |
| category_utilities | qwen2.5:3b | 1 | 5 | 19.6 | 0 | 0 |
| category_rent | qwen2.5:3b | 2 | 8 | 32.2 | 0 | 0 |
| category_entertainment | qwen2.5:3b | 2 | 6 | 24.0 | 0 | 0 |
| category_health | qwen2.5:3b | 2 | 6 | 24.2 | 0 | 0 |
| category_office | qwen2.5:3b | 1 | 4 | 16.5 | 0 | 0 |
| category_fix | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| note_blank | qwen2.5:3b | 5 | 25 | 89.3 | 0 | 0 |
| note_monthly | qwen2.5:3b | 1 | 4 | 16.5 | 0 | 0 |
| note_reimbursable | qwen2.5:3b | 1 | 3 | 14.4 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:3b | 1 | 4 | 17.1 | 0 | 0 |
| note_receipt_attached | qwen2.5:3b | 1 | 3 | 13.2 | 0 | 0 |
| note_paid_by_card | qwen2.5:3b | 2 | 7 | 28.9 | 0 | 0 |
| note_auto_pay | qwen2.5:3b | 2 | 6 | 24.0 | 0 | 0 |
| note_gift | qwen2.5:3b | 1 | 3 | 13.1 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 11 | 34.7 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 6 | 8.9 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 7 | 9.3 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 5 | 18.6 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 7 | 10.9 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 6 | 24.4 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 6 | 19.5 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 4 | 6.0 | 0 | 0 |
| dedup_other | qwen2.5:3b | 1 | 3 | 11.5 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 260 | 33 | 0.4% | 0.3% | ollama: 1 |
| amount | 8796 | 3064 | 17.6% | 15.6% | ollama: 14 |
| date | 11091 | 3230 | 21.2% | 17.1% | ollama: 14 |
| vendor_whole_harvest_market | 442 | 174 | 0.9% | 1.1% | ollama: 1 |
| vendor_corner_grocer | 435 | 169 | 0.9% | 1.0% | ollama: 1 |
| vendor_fresh_fields | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_daily_pantry | 488 | 227 | 1.1% | 1.3% | ollama: 1 |
| vendor_blue_fork_bistro | 391 | 137 | 0.8% | 0.9% | ollama: 1 |
| vendor_taco_lane | 430 | 168 | 0.9% | 1.0% | ollama: 1 |
| vendor_noodle_house | 321 | 67 | 0.6% | 0.5% | ollama: 1 |
| vendor_sunrise_diner | 330 | 58 | 0.6% | 0.5% | ollama: 1 |
| vendor_metro_transit | 425 | 115 | 0.8% | 0.8% | ollama: 1 |
| vendor_city_cab_co | 435 | 177 | 0.9% | 1.1% | ollama: 1 |
| vendor_rapid_rail | 318 | 56 | 0.6% | 0.5% | ollama: 1 |
| vendor_blue_line_scooters | 329 | 68 | 0.6% | 0.5% | ollama: 1 |
| vendor_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_clearwater_utility | 442 | 178 | 0.9% | 1.1% | ollama: 1 |
| vendor_fiber_net | 319 | 59 | 0.6% | 0.5% | ollama: 1 |
| vendor_metro_gas | 310 | 57 | 0.5% | 0.5% | ollama: 1 |
| vendor_maple_court_apartments | 458 | 184 | 1.0% | 1.1% | ollama: 1 |
| vendor_riverside_lofts | 522 | 243 | 1.1% | 1.4% | ollama: 1 |
| vendor_oak_street_property | 329 | 64 | 0.6% | 0.5% | ollama: 1 |
| vendor_starlight_cinema | 381 | 136 | 0.8% | 0.9% | ollama: 1 |
| vendor_vinyl_vault | 373 | 113 | 0.7% | 0.8% | ollama: 1 |
| vendor_game_den | 361 | 112 | 0.7% | 0.7% | ollama: 1 |
| vendor_riverside_theater | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_greenleaf_pharmacy | 384 | 121 | 0.7% | 0.8% | ollama: 1 |
| vendor_summit_dental | 380 | 117 | 0.7% | 0.8% | ollama: 1 |
| vendor_wellness_clinic | 383 | 120 | 0.7% | 0.8% | ollama: 1 |
| vendor_clear_vision_optics | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_paper_trail_supply | 380 | 116 | 0.7% | 0.8% | ollama: 1 |
| vendor_desk_depot | 315 | 59 | 0.6% | 0.5% | ollama: 1 |
| vendor_print_hub | 314 | 72 | 0.6% | 0.5% | ollama: 1 |
| vendor_cable_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_fix | 432 | 68 | 0.7% | 0.6% | ollama: 1 |
| category_groceries | 1377 | 580 | 2.9% | 3.1% | ollama: 3 |
| category_dining | 901 | 396 | 1.9% | 2.1% | ollama: 2 |
| category_transport | 941 | 457 | 2.1% | 2.4% | ollama: 2 |
| category_utilities | 531 | 287 | 1.2% | 1.6% | ollama: 1 |
| category_rent | 974 | 487 | 2.2% | 2.6% | ollama: 2 |
| category_entertainment | 841 | 353 | 1.8% | 1.9% | ollama: 2 |
| category_health | 841 | 350 | 1.8% | 1.9% | ollama: 2 |
| category_office | 475 | 233 | 1.0% | 1.3% | ollama: 1 |
| category_fix | 0 | 0 | 0.0% | 0.0% | n/a |
| note_blank | 2541 | 1396 | 5.8% | 7.1% | ollama: 5 |
| note_monthly | 472 | 231 | 1.0% | 1.3% | ollama: 1 |
| note_reimbursable | 455 | 187 | 1.0% | 1.1% | ollama: 1 |
| note_shared_with_roommate | 493 | 234 | 1.1% | 1.4% | ollama: 1 |
| note_receipt_attached | 428 | 177 | 0.9% | 1.0% | ollama: 1 |
| note_paid_by_card | 944 | 420 | 2.0% | 2.3% | ollama: 2 |
| note_auto_pay | 853 | 349 | 1.8% | 1.9% | ollama: 2 |
| note_gift | 418 | 176 | 0.9% | 1.0% | ollama: 1 |
| dedup_groceries | 888 | 522 | 2.1% | 2.7% | ollama: 1 |
| dedup_dining | 608 | 94 | 1.0% | 0.7% | ollama: 1 |
| dedup_transport | 665 | 90 | 1.1% | 0.7% | ollama: 1 |
| dedup_utilities | 555 | 292 | 1.3% | 1.5% | ollama: 1 |
| dedup_rent | 689 | 110 | 1.2% | 0.9% | ollama: 1 |
| dedup_entertainment | 608 | 344 | 1.4% | 1.9% | ollama: 1 |
| dedup_health | 615 | 306 | 1.4% | 1.5% | ollama: 1 |
| dedup_office | 500 | 62 | 0.8% | 0.5% | ollama: 1 |
| dedup_other | 445 | 180 | 0.9% | 0.9% | ollama: 1 |

Most request time: **date** (17.1%). Most tokens: **date** (21.2%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 43018
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/route-3b-b4.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `d123227b108f`, stock `13571dac3037`.
