# Fight card: Otari Fight Night

**route-3b** beat the stock team by **+59.3 points**: net repair 96.3% vs 37.0% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-30T03:02:36+00:00.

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
| Net repair | 37.0% | **96.3%** (+59.3) |
| Problems fixed | 43 / 81 | 78 / 81 |
| Clean cells broken | 13 | 0 |
| Cells exactly right (reference) | 80.0% | 98.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 5 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 33 | 20 |
| Request seconds (including failures) | 693.5 | 1810.2 |
| Requests | 12 | 122 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 19.2 | 49.9 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 90.0%, vendor 17.6%, amount 84.6%, category 35.7%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 100.0%, amount 100.0%, category 89.3%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 122 |
| Errors | 0 | 0 |
| Prompt tokens | 17552 | 63240 |
| Completion tokens | 6650 | 17944 |
| Avg gateway latency (ms) | 57757 | 14796 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 3 | 7.0 | 0 | 0 |
| amount | qwen2.5:3b | 28 | 55 | 313.2 | 0 | 0 |
| date | qwen2.5:3b | 28 | 55 | 306.2 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:3b | 1 | 3 | 18.6 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:3b | 1 | 3 | 18.4 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:3b | 1 | 4 | 23.6 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 15.6 | 0 | 0 |
| vendor_taco_lane | qwen2.5:3b | 1 | 3 | 18.7 | 0 | 0 |
| vendor_noodle_house | qwen2.5:3b | 1 | 1 | 9.1 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:3b | 1 | 1 | 9.5 | 0 | 0 |
| vendor_metro_transit | qwen2.5:3b | 1 | 3 | 14.9 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:3b | 1 | 3 | 18.6 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:3b | 1 | 1 | 9.1 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:3b | 1 | 1 | 10.0 | 0 | 0 |
| vendor_northside_power | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:3b | 1 | 3 | 18.9 | 0 | 0 |
| vendor_fiber_net | qwen2.5:3b | 1 | 1 | 9.3 | 0 | 0 |
| vendor_metro_gas | qwen2.5:3b | 1 | 1 | 9.1 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:3b | 1 | 3 | 21.4 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:3b | 1 | 4 | 25.1 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:3b | 1 | 1 | 9.9 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:3b | 1 | 2 | 15.6 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:3b | 1 | 2 | 13.4 | 0 | 0 |
| vendor_game_den | qwen2.5:3b | 1 | 2 | 13.3 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 14.2 | 0 | 0 |
| vendor_summit_dental | qwen2.5:3b | 1 | 2 | 14.0 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:3b | 1 | 2 | 15.7 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:3b | 1 | 2 | 13.8 | 0 | 0 |
| vendor_desk_depot | qwen2.5:3b | 1 | 1 | 9.1 | 0 | 0 |
| vendor_print_hub | qwen2.5:3b | 1 | 1 | 10.0 | 0 | 0 |
| vendor_cable_depot | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_fix | qwen2.5:3b | 1 | 1 | 12.1 | 0 | 0 |
| category_groceries | qwen2.5:3b | 3 | 11 | 53.2 | 0 | 0 |
| category_dining | qwen2.5:3b | 2 | 7 | 37.2 | 0 | 0 |
| category_transport | qwen2.5:3b | 2 | 8 | 43.0 | 0 | 0 |
| category_utilities | qwen2.5:3b | 1 | 5 | 28.9 | 0 | 0 |
| category_rent | qwen2.5:3b | 2 | 8 | 46.9 | 0 | 0 |
| category_entertainment | qwen2.5:3b | 2 | 6 | 33.8 | 0 | 0 |
| category_health | qwen2.5:3b | 2 | 6 | 34.2 | 0 | 0 |
| category_office | qwen2.5:3b | 1 | 4 | 23.7 | 0 | 0 |
| category_fix | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| note_blank | qwen2.5:3b | 5 | 25 | 121.8 | 0 | 0 |
| note_monthly | qwen2.5:3b | 1 | 4 | 23.6 | 0 | 0 |
| note_reimbursable | qwen2.5:3b | 1 | 3 | 20.2 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:3b | 1 | 4 | 24.2 | 0 | 0 |
| note_receipt_attached | qwen2.5:3b | 1 | 3 | 19.0 | 0 | 0 |
| note_paid_by_card | qwen2.5:3b | 2 | 7 | 40.0 | 0 | 0 |
| note_auto_pay | qwen2.5:3b | 2 | 6 | 33.6 | 0 | 0 |
| note_gift | qwen2.5:3b | 1 | 3 | 18.4 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 11 | 23.8 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 6 | 13.3 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 7 | 14.0 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 5 | 25.8 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 7 | 16.0 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 6 | 34.3 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 6 | 27.6 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 4 | 20.4 | 0 | 0 |
| dedup_other | qwen2.5:3b | 1 | 3 | 15.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 260 | 33 | 0.4% | 0.4% | ollama: 1 |
| amount | 14452 | 3304 | 21.9% | 17.3% | ollama: 28 |
| date | 19043 | 3218 | 27.4% | 16.9% | ollama: 28 |
| vendor_whole_harvest_market | 442 | 174 | 0.8% | 1.0% | ollama: 1 |
| vendor_corner_grocer | 435 | 169 | 0.7% | 1.0% | ollama: 1 |
| vendor_fresh_fields | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_daily_pantry | 488 | 227 | 0.9% | 1.3% | ollama: 1 |
| vendor_blue_fork_bistro | 391 | 137 | 0.7% | 0.9% | ollama: 1 |
| vendor_taco_lane | 430 | 168 | 0.7% | 1.0% | ollama: 1 |
| vendor_noodle_house | 321 | 57 | 0.5% | 0.5% | ollama: 1 |
| vendor_sunrise_diner | 330 | 58 | 0.5% | 0.5% | ollama: 1 |
| vendor_metro_transit | 425 | 115 | 0.7% | 0.8% | ollama: 1 |
| vendor_city_cab_co | 435 | 177 | 0.8% | 1.0% | ollama: 1 |
| vendor_rapid_rail | 318 | 56 | 0.5% | 0.5% | ollama: 1 |
| vendor_blue_line_scooters | 329 | 68 | 0.5% | 0.6% | ollama: 1 |
| vendor_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_clearwater_utility | 442 | 178 | 0.8% | 1.0% | ollama: 1 |
| vendor_fiber_net | 319 | 59 | 0.5% | 0.5% | ollama: 1 |
| vendor_metro_gas | 310 | 57 | 0.5% | 0.5% | ollama: 1 |
| vendor_maple_court_apartments | 458 | 211 | 0.8% | 1.2% | ollama: 1 |
| vendor_riverside_lofts | 522 | 243 | 0.9% | 1.4% | ollama: 1 |
| vendor_oak_street_property | 329 | 64 | 0.5% | 0.5% | ollama: 1 |
| vendor_starlight_cinema | 381 | 136 | 0.6% | 0.9% | ollama: 1 |
| vendor_vinyl_vault | 373 | 113 | 0.6% | 0.7% | ollama: 1 |
| vendor_game_den | 361 | 112 | 0.6% | 0.7% | ollama: 1 |
| vendor_riverside_theater | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_greenleaf_pharmacy | 384 | 121 | 0.6% | 0.8% | ollama: 1 |
| vendor_summit_dental | 380 | 117 | 0.6% | 0.8% | ollama: 1 |
| vendor_wellness_clinic | 383 | 138 | 0.6% | 0.9% | ollama: 1 |
| vendor_clear_vision_optics | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_paper_trail_supply | 380 | 116 | 0.6% | 0.8% | ollama: 1 |
| vendor_desk_depot | 315 | 59 | 0.5% | 0.5% | ollama: 1 |
| vendor_print_hub | 314 | 72 | 0.5% | 0.6% | ollama: 1 |
| vendor_cable_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_fix | 432 | 68 | 0.6% | 0.7% | ollama: 1 |
| category_groceries | 1377 | 571 | 2.4% | 2.9% | ollama: 3 |
| category_dining | 901 | 396 | 1.6% | 2.1% | ollama: 2 |
| category_transport | 941 | 457 | 1.7% | 2.4% | ollama: 2 |
| category_utilities | 531 | 287 | 1.0% | 1.6% | ollama: 1 |
| category_rent | 974 | 487 | 1.8% | 2.6% | ollama: 2 |
| category_entertainment | 841 | 353 | 1.5% | 1.9% | ollama: 2 |
| category_health | 841 | 350 | 1.5% | 1.9% | ollama: 2 |
| category_office | 475 | 233 | 0.9% | 1.3% | ollama: 1 |
| category_fix | 0 | 0 | 0.0% | 0.0% | n/a |
| note_blank | 2541 | 1396 | 4.8% | 6.7% | ollama: 5 |
| note_monthly | 472 | 231 | 0.9% | 1.3% | ollama: 1 |
| note_reimbursable | 455 | 187 | 0.8% | 1.1% | ollama: 1 |
| note_shared_with_roommate | 493 | 234 | 0.9% | 1.3% | ollama: 1 |
| note_receipt_attached | 428 | 177 | 0.7% | 1.1% | ollama: 1 |
| note_paid_by_card | 944 | 420 | 1.7% | 2.2% | ollama: 2 |
| note_auto_pay | 853 | 349 | 1.5% | 1.9% | ollama: 2 |
| note_gift | 418 | 176 | 0.7% | 1.0% | ollama: 1 |
| dedup_groceries | 888 | 163 | 1.3% | 1.3% | ollama: 1 |
| dedup_dining | 608 | 94 | 0.9% | 0.7% | ollama: 1 |
| dedup_transport | 665 | 90 | 0.9% | 0.8% | ollama: 1 |
| dedup_utilities | 555 | 292 | 1.0% | 1.4% | ollama: 1 |
| dedup_rent | 689 | 110 | 1.0% | 0.9% | ollama: 1 |
| dedup_entertainment | 608 | 344 | 1.2% | 1.9% | ollama: 1 |
| dedup_health | 615 | 306 | 1.1% | 1.5% | ollama: 1 |
| dedup_office | 500 | 236 | 0.9% | 1.1% | ollama: 1 |
| dedup_other | 445 | 180 | 0.8% | 0.9% | ollama: 1 |

Most request time: **amount** (17.3%). Most tokens: **date** (27.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 43018
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `4818ec37d925`, stock `13571dac3037`.
