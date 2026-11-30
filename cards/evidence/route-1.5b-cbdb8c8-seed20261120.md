# Fight card: Otari Fight Night

**route-1.5b** beat the stock team by **+10.3 points**: net repair 52.3% vs 42.0% on 50 rows (63 messy, 88 problems), preset `medium`. Generated 2026-11-29T19:36:06+00:00.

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
| Team file | `teams/stock.yml` | `experiments/route-1.5b.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:1.5b` |
| Net repair | 42.0% | **52.3%** (+10.3) |
| Problems fixed | 49 / 88 | 55 / 88 |
| Clean cells broken | 12 | 9 |
| Cells exactly right (reference) | 80.4% | 78.0% |
| Duplicates kept | 0 | 5 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 1 |
| Rows a model lost or garbled (kept as-is) | 26 | 8 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 36 | 33 |
| Request seconds (including failures) | 1077.4 | 1114.3 |
| Requests | 14 | 111 |
| Model weights loaded | 1.93 GB | 0.99 GB |
| Net repair per GB | 21.8 | 52.8 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 79.2%, vendor 47.6%, amount 77.8%, category 21.1%, note 33.3%

Repair rate per column, yours: date 75.0%, vendor 66.7%, amount 83.3%, category 21.1%, note 66.7%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 14 | 111 |
| Errors | 0 | 0 |
| Prompt tokens | 19868 | 58182 |
| Completion tokens | 7853 | 14222 |
| Avg gateway latency (ms) | 76944 | 10027 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:1.5b | 1 | 6 | 6.6 | 1 | 0 |
| amount | qwen2.5:1.5b | 29 | 58 | 193.6 | 0 | 0 |
| date | qwen2.5:1.5b | 29 | 58 | 220.6 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:1.5b | 1 | 2 | 9.0 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:1.5b | 1 | 4 | 15.6 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:1.5b | 1 | 1 | 5.6 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:1.5b | 1 | 3 | 7.1 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:1.5b | 1 | 2 | 6.7 | 0 | 0 |
| vendor_taco_lane | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_noodle_house | qwen2.5:1.5b | 1 | 2 | 5.4 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:1.5b | 1 | 2 | 9.0 | 0 | 0 |
| vendor_metro_transit | qwen2.5:1.5b | 1 | 2 | 6.1 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:1.5b | 1 | 2 | 8.1 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:1.5b | 1 | 1 | 4.9 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:1.5b | 1 | 3 | 12.4 | 0 | 0 |
| vendor_northside_power | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_fiber_net | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_metro_gas | qwen2.5:1.5b | 1 | 1 | 5.5 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:1.5b | 1 | 4 | 16.4 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:1.5b | 1 | 1 | 5.9 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:1.5b | 1 | 4 | 15.3 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:1.5b | 1 | 2 | 8.3 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_game_den | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:1.5b | 1 | 3 | 7.1 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:1.5b | 1 | 2 | 9.0 | 0 | 0 |
| vendor_summit_dental | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:1.5b | 1 | 5 | 18.9 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:1.5b | 1 | 2 | 5.8 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:1.5b | 1 | 1 | 5.5 | 0 | 0 |
| vendor_desk_depot | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_print_hub | qwen2.5:1.5b | 1 | 1 | 5.1 | 0 | 0 |
| vendor_cable_depot | qwen2.5:1.5b | 1 | 4 | 8.6 | 0 | 0 |
| vendor_fix | qwen2.5:1.5b | 2 | 4 | 16.1 | 0 | 0 |
| category_groceries | qwen2.5:1.5b | 1 | 10 | 16.9 | 0 | 0 |
| category_dining | qwen2.5:1.5b | 1 | 4 | 8.0 | 0 | 0 |
| category_transport | qwen2.5:1.5b | 1 | 8 | 31.7 | 0 | 0 |
| category_utilities | qwen2.5:1.5b | 1 | 1 | 5.0 | 0 | 0 |
| category_rent | qwen2.5:1.5b | 1 | 10 | 33.0 | 0 | 0 |
| category_entertainment | qwen2.5:1.5b | 1 | 5 | 9.8 | 0 | 0 |
| category_health | qwen2.5:1.5b | 1 | 9 | 15.5 | 0 | 0 |
| category_office | qwen2.5:1.5b | 1 | 5 | 15.9 | 0 | 0 |
| category_fix | qwen2.5:1.5b | 2 | 6 | 22.6 | 1 | 0 |
| note_blank | qwen2.5:1.5b | 2 | 21 | 70.3 | 0 | 0 |
| note_monthly | qwen2.5:1.5b | 1 | 1 | 5.2 | 0 | 0 |
| note_reimbursable | qwen2.5:1.5b | 1 | 5 | 21.6 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:1.5b | 1 | 8 | 33.2 | 0 | 0 |
| note_receipt_attached | qwen2.5:1.5b | 1 | 5 | 19.8 | 0 | 0 |
| note_paid_by_card | qwen2.5:1.5b | 1 | 10 | 17.8 | 0 | 0 |
| note_auto_pay | qwen2.5:1.5b | 1 | 4 | 8.5 | 0 | 0 |
| note_gift | qwen2.5:1.5b | 1 | 3 | 12.5 | 0 | 0 |
| dedup_groceries | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_dining | qwen2.5:1.5b | 1 | 6 | 20.2 | 0 | 0 |
| dedup_transport | qwen2.5:1.5b | 1 | 5 | 16.3 | 0 | 0 |
| dedup_utilities | qwen2.5:1.5b | 1 | 1 | 4.3 | 0 | 0 |
| dedup_rent | qwen2.5:1.5b | 1 | 10 | 25.8 | 2 | 0 |
| dedup_entertainment | qwen2.5:1.5b | 1 | 5 | 8.2 | 0 | 0 |
| dedup_health | qwen2.5:1.5b | 1 | 9 | 16.0 | 0 | 0 |
| dedup_office | qwen2.5:1.5b | 1 | 6 | 8.5 | 2 | 0 |
| dedup_other | qwen2.5:1.5b | 1 | 16 | 29.5 | 2 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 355 | 33 | 0.5% | 0.6% | ollama: 1 |
| amount | 15036 | 2678 | 24.5% | 17.4% | ollama: 29 |
| date | 19775 | 3238 | 31.8% | 19.8% | ollama: 29 |
| vendor_whole_harvest_market | 285 | 119 | 0.6% | 0.8% | ollama: 1 |
| vendor_corner_grocer | 397 | 233 | 0.9% | 1.4% | ollama: 1 |
| vendor_fresh_fields | 218 | 60 | 0.4% | 0.5% | ollama: 1 |
| vendor_daily_pantry | 346 | 51 | 0.5% | 0.6% | ollama: 1 |
| vendor_blue_fork_bistro | 292 | 62 | 0.5% | 0.6% | ollama: 1 |
| vendor_taco_lane | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_noodle_house | 284 | 32 | 0.4% | 0.5% | ollama: 1 |
| vendor_sunrise_diner | 288 | 117 | 0.6% | 0.8% | ollama: 1 |
| vendor_metro_transit | 284 | 48 | 0.5% | 0.5% | ollama: 1 |
| vendor_city_cab_co | 281 | 93 | 0.5% | 0.7% | ollama: 1 |
| vendor_rapid_rail | 221 | 45 | 0.4% | 0.4% | ollama: 1 |
| vendor_blue_line_scooters | 348 | 177 | 0.7% | 1.1% | ollama: 1 |
| vendor_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_clearwater_utility | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_fiber_net | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_metro_gas | 217 | 60 | 0.4% | 0.5% | ollama: 1 |
| vendor_maple_court_apartments | 418 | 244 | 0.9% | 1.5% | ollama: 1 |
| vendor_riverside_lofts | 238 | 62 | 0.4% | 0.5% | ollama: 1 |
| vendor_oak_street_property | 397 | 228 | 0.9% | 1.4% | ollama: 1 |
| vendor_starlight_cinema | 287 | 96 | 0.5% | 0.7% | ollama: 1 |
| vendor_vinyl_vault | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_game_den | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_riverside_theater | 352 | 49 | 0.6% | 0.6% | ollama: 1 |
| vendor_greenleaf_pharmacy | 288 | 120 | 0.6% | 0.8% | ollama: 1 |
| vendor_summit_dental | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_wellness_clinic | 456 | 287 | 1.0% | 1.7% | ollama: 1 |
| vendor_clear_vision_optics | 297 | 37 | 0.5% | 0.5% | ollama: 1 |
| vendor_paper_trail_supply | 224 | 58 | 0.4% | 0.5% | ollama: 1 |
| vendor_desk_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_print_hub | 217 | 48 | 0.4% | 0.5% | ollama: 1 |
| vendor_cable_depot | 394 | 64 | 0.6% | 0.8% | ollama: 1 |
| vendor_fix | 945 | 161 | 1.5% | 1.4% | ollama: 2 |
| category_groceries | 738 | 134 | 1.2% | 1.5% | ollama: 1 |
| category_dining | 390 | 56 | 0.6% | 0.7% | ollama: 1 |
| category_transport | 607 | 464 | 1.5% | 2.8% | ollama: 1 |
| category_utilities | 212 | 48 | 0.4% | 0.4% | ollama: 1 |
| category_rent | 737 | 419 | 1.6% | 3.0% | ollama: 1 |
| category_entertainment | 456 | 70 | 0.7% | 0.9% | ollama: 1 |
| category_health | 673 | 112 | 1.1% | 1.4% | ollama: 1 |
| category_office | 433 | 221 | 0.9% | 1.4% | ollama: 1 |
| category_fix | 913 | 277 | 1.6% | 2.0% | ollama: 2 |
| note_blank | 1456 | 928 | 3.3% | 6.3% | ollama: 2 |
| note_monthly | 212 | 49 | 0.4% | 0.5% | ollama: 1 |
| note_reimbursable | 471 | 307 | 1.1% | 1.9% | ollama: 1 |
| note_shared_with_roommate | 641 | 487 | 1.6% | 3.0% | ollama: 1 |
| note_receipt_attached | 449 | 297 | 1.0% | 1.8% | ollama: 1 |
| note_paid_by_card | 751 | 144 | 1.2% | 1.6% | ollama: 1 |
| note_auto_pay | 393 | 63 | 0.6% | 0.8% | ollama: 1 |
| note_gift | 324 | 175 | 0.7% | 1.1% | ollama: 1 |
| dedup_groceries | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_dining | 582 | 297 | 1.2% | 1.8% | ollama: 1 |
| dedup_transport | 514 | 247 | 1.1% | 1.5% | ollama: 1 |
| dedup_utilities | 293 | 63 | 0.5% | 0.4% | ollama: 1 |
| dedup_rent | 814 | 349 | 1.6% | 2.3% | ollama: 1 |
| dedup_entertainment | 533 | 71 | 0.8% | 0.7% | ollama: 1 |
| dedup_health | 751 | 151 | 1.2% | 1.4% | ollama: 1 |
| dedup_office | 574 | 66 | 0.9% | 0.8% | ollama: 1 |
| dedup_other | 1125 | 227 | 1.9% | 2.6% | ollama: 1 |

Most request time: **date** (19.8%). Most tokens: **date** (31.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 27204
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/route-1.5b.yml SEED=20261120 PRESET=medium ROWS=50 make fight`. Messy file sha256 `f244b6558da5`. Team file sha256 `dc3fab52ddc1`, stock `13571dac3037`.
