# Fight card: Otari Fight Night

**route-3b** beat the stock team by **+61.8 points**: net repair 91.4% vs 29.6% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-29T19:54:20+00:00.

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
| Team file | `teams/stock.yml` | `experiments/route-3b.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 29.6% | **91.4%** (+61.8) |
| Problems fixed | 47 / 81 | 74 / 81 |
| Clean cells broken | 23 | 0 |
| Cells exactly right (reference) | 78.5% | 94.0% |
| Duplicates kept | 0 | 2 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 8 | 12 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 29 | 14 |
| Request seconds (including failures) | 886.3 | 2398.9 |
| Requests | 12 | 110 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 15.3 | 47.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.0%, vendor 29.4%, amount 76.9%, category 42.9%, note 100.0%

Repair rate per column, yours: date 100.0%, vendor 94.1%, amount 100.0%, category 78.6%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 110 |
| Errors | 0 | 0 |
| Prompt tokens | 17572 | 55806 |
| Completion tokens | 6571 | 18498 |
| Avg gateway latency (ms) | 73848 | 21799 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:3b | 1 | 3 | 6.6 | 0 | 0 |
| amount | qwen2.5:3b | 28 | 55 | 408.7 | 0 | 0 |
| date | qwen2.5:3b | 28 | 55 | 410.7 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:3b | 1 | 3 | 23.4 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:3b | 1 | 3 | 22.9 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:3b | 1 | 4 | 29.5 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:3b | 1 | 2 | 18.4 | 0 | 0 |
| vendor_taco_lane | qwen2.5:3b | 1 | 3 | 22.1 | 0 | 0 |
| vendor_noodle_house | qwen2.5:3b | 1 | 1 | 9.9 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:3b | 1 | 1 | 9.8 | 0 | 0 |
| vendor_metro_transit | qwen2.5:3b | 1 | 3 | 22.1 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:3b | 1 | 3 | 24.0 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:3b | 1 | 1 | 9.7 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:3b | 1 | 1 | 10.0 | 0 | 0 |
| vendor_northside_power | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:3b | 1 | 3 | 23.5 | 0 | 0 |
| vendor_fiber_net | qwen2.5:3b | 1 | 1 | 10.0 | 0 | 0 |
| vendor_metro_gas | qwen2.5:3b | 1 | 1 | 9.9 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:3b | 1 | 3 | 24.1 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:3b | 1 | 4 | 31.7 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:3b | 1 | 1 | 10.6 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:3b | 1 | 2 | 17.6 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:3b | 1 | 2 | 16.0 | 0 | 0 |
| vendor_game_den | qwen2.5:3b | 1 | 2 | 15.6 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:3b | 1 | 2 | 16.8 | 0 | 0 |
| vendor_summit_dental | qwen2.5:3b | 1 | 2 | 16.3 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:3b | 1 | 2 | 16.4 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:3b | 1 | 2 | 16.3 | 0 | 0 |
| vendor_desk_depot | qwen2.5:3b | 1 | 1 | 10.0 | 0 | 0 |
| vendor_print_hub | qwen2.5:3b | 1 | 1 | 10.5 | 0 | 0 |
| vendor_cable_depot | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_fix | qwen2.5:3b | 1 | 1 | 12.5 | 0 | 0 |
| category_groceries | qwen2.5:3b | 1 | 11 | 75.3 | 11 | 0 |
| category_dining | qwen2.5:3b | 1 | 7 | 50.8 | 0 | 0 |
| category_transport | qwen2.5:3b | 1 | 8 | 58.2 | 0 | 0 |
| category_utilities | qwen2.5:3b | 1 | 5 | 36.6 | 0 | 0 |
| category_rent | qwen2.5:3b | 1 | 8 | 62.0 | 0 | 0 |
| category_entertainment | qwen2.5:3b | 1 | 6 | 44.3 | 0 | 0 |
| category_health | qwen2.5:3b | 1 | 6 | 44.3 | 0 | 0 |
| category_office | qwen2.5:3b | 1 | 4 | 30.6 | 0 | 0 |
| category_fix | qwen2.5:3b | 0 | 0 | 0.0 | 0 | 0 |
| note_blank | qwen2.5:3b | 2 | 25 | 182.3 | 0 | 0 |
| note_monthly | qwen2.5:3b | 1 | 4 | 22.6 | 1 | 0 |
| note_reimbursable | qwen2.5:3b | 1 | 3 | 24.6 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:3b | 1 | 4 | 30.3 | 0 | 0 |
| note_receipt_attached | qwen2.5:3b | 1 | 3 | 23.1 | 0 | 0 |
| note_paid_by_card | qwen2.5:3b | 1 | 7 | 52.7 | 0 | 0 |
| note_auto_pay | qwen2.5:3b | 1 | 6 | 44.0 | 0 | 0 |
| note_gift | qwen2.5:3b | 1 | 3 | 22.6 | 0 | 0 |
| dedup_groceries | qwen2.5:3b | 1 | 5 | 36.5 | 0 | 0 |
| dedup_dining | qwen2.5:3b | 1 | 7 | 49.6 | 0 | 0 |
| dedup_transport | qwen2.5:3b | 1 | 8 | 17.5 | 0 | 0 |
| dedup_utilities | qwen2.5:3b | 1 | 5 | 36.6 | 0 | 0 |
| dedup_rent | qwen2.5:3b | 1 | 8 | 62.3 | 0 | 0 |
| dedup_entertainment | qwen2.5:3b | 1 | 6 | 15.5 | 0 | 0 |
| dedup_health | qwen2.5:3b | 1 | 6 | 43.4 | 0 | 0 |
| dedup_office | qwen2.5:3b | 1 | 4 | 9.7 | 0 | 0 |
| dedup_other | qwen2.5:3b | 1 | 6 | 38.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 260 | 33 | 0.4% | 0.3% | ollama: 1 |
| amount | 14452 | 3249 | 23.8% | 17.0% | ollama: 28 |
| date | 19043 | 3251 | 30.0% | 17.1% | ollama: 28 |
| vendor_whole_harvest_market | 344 | 174 | 0.7% | 1.0% | ollama: 1 |
| vendor_corner_grocer | 338 | 169 | 0.7% | 1.0% | ollama: 1 |
| vendor_fresh_fields | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_daily_pantry | 392 | 231 | 0.8% | 1.2% | ollama: 1 |
| vendor_blue_fork_bistro | 292 | 137 | 0.6% | 0.8% | ollama: 1 |
| vendor_taco_lane | 333 | 168 | 0.7% | 0.9% | ollama: 1 |
| vendor_noodle_house | 225 | 67 | 0.4% | 0.4% | ollama: 1 |
| vendor_sunrise_diner | 231 | 68 | 0.4% | 0.4% | ollama: 1 |
| vendor_metro_transit | 330 | 170 | 0.7% | 0.9% | ollama: 1 |
| vendor_city_cab_co | 339 | 177 | 0.7% | 1.0% | ollama: 1 |
| vendor_rapid_rail | 222 | 66 | 0.4% | 0.4% | ollama: 1 |
| vendor_blue_line_scooters | 231 | 68 | 0.4% | 0.4% | ollama: 1 |
| vendor_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_clearwater_utility | 345 | 178 | 0.7% | 1.0% | ollama: 1 |
| vendor_fiber_net | 223 | 69 | 0.4% | 0.4% | ollama: 1 |
| vendor_metro_gas | 216 | 67 | 0.4% | 0.4% | ollama: 1 |
| vendor_maple_court_apartments | 359 | 184 | 0.7% | 1.0% | ollama: 1 |
| vendor_riverside_lofts | 422 | 243 | 0.9% | 1.3% | ollama: 1 |
| vendor_oak_street_property | 233 | 74 | 0.4% | 0.4% | ollama: 1 |
| vendor_starlight_cinema | 284 | 136 | 0.6% | 0.7% | ollama: 1 |
| vendor_vinyl_vault | 277 | 113 | 0.5% | 0.7% | ollama: 1 |
| vendor_game_den | 268 | 112 | 0.5% | 0.7% | ollama: 1 |
| vendor_riverside_theater | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_greenleaf_pharmacy | 286 | 121 | 0.5% | 0.7% | ollama: 1 |
| vendor_summit_dental | 283 | 117 | 0.5% | 0.7% | ollama: 1 |
| vendor_wellness_clinic | 285 | 120 | 0.5% | 0.7% | ollama: 1 |
| vendor_clear_vision_optics | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_paper_trail_supply | 282 | 118 | 0.5% | 0.7% | ollama: 1 |
| vendor_desk_depot | 219 | 69 | 0.4% | 0.4% | ollama: 1 |
| vendor_print_hub | 220 | 72 | 0.4% | 0.4% | ollama: 1 |
| vendor_cable_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_fix | 432 | 68 | 0.7% | 0.5% | ollama: 1 |
| category_groceries | 773 | 575 | 1.8% | 3.1% | ollama: 1 |
| category_dining | 552 | 394 | 1.3% | 2.1% | ollama: 1 |
| category_transport | 601 | 454 | 1.4% | 2.4% | ollama: 1 |
| category_utilities | 439 | 287 | 1.0% | 1.5% | ollama: 1 |
| category_rent | 634 | 484 | 1.5% | 2.6% | ollama: 1 |
| category_entertainment | 492 | 341 | 1.1% | 1.8% | ollama: 1 |
| category_health | 501 | 347 | 1.1% | 1.8% | ollama: 1 |
| category_office | 383 | 237 | 0.8% | 1.3% | ollama: 1 |
| category_fix | 0 | 0 | 0.0% | 0.0% | n/a |
| note_blank | 1663 | 1387 | 4.1% | 7.6% | ollama: 2 |
| note_monthly | 379 | 173 | 0.7% | 0.9% | ollama: 1 |
| note_reimbursable | 356 | 187 | 0.7% | 1.0% | ollama: 1 |
| note_shared_with_roommate | 396 | 234 | 0.8% | 1.3% | ollama: 1 |
| note_receipt_attached | 333 | 177 | 0.7% | 1.0% | ollama: 1 |
| note_paid_by_card | 581 | 417 | 1.3% | 2.2% | ollama: 1 |
| note_auto_pay | 501 | 346 | 1.1% | 1.8% | ollama: 1 |
| note_gift | 325 | 176 | 0.7% | 0.9% | ollama: 1 |
| dedup_groceries | 517 | 296 | 1.1% | 1.5% | ollama: 1 |
| dedup_dining | 627 | 399 | 1.4% | 2.1% | ollama: 1 |
| dedup_transport | 682 | 106 | 1.1% | 0.7% | ollama: 1 |
| dedup_utilities | 517 | 297 | 1.1% | 1.5% | ollama: 1 |
| dedup_rent | 710 | 495 | 1.6% | 2.6% | ollama: 1 |
| dedup_entertainment | 570 | 84 | 0.9% | 0.6% | ollama: 1 |
| dedup_health | 577 | 352 | 1.3% | 1.8% | ollama: 1 |
| dedup_office | 462 | 59 | 0.7% | 0.4% | ollama: 1 |
| dedup_other | 569 | 305 | 1.2% | 1.6% | ollama: 1 |

Most request time: **date** (17.1%). Most tokens: **date** (30.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 27204
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/route-3b.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `333d31176e1f`, stock `13571dac3037`.
