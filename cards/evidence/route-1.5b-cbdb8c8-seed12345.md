# Fight card: Otari Fight Night

**route-1.5b** beat the stock team by **+22.2 points**: net repair 56.8% vs 34.6% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-29T19:33:35+00:00.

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
| Net repair | 34.6% | **56.8%** (+22.2) |
| Problems fixed | 47 / 81 | 54 / 81 |
| Clean cells broken | 19 | 8 |
| Cells exactly right (reference) | 79.6% | 86.0% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 2 | 0 |
| Rows a model lost or garbled (kept as-is) | 7 | 1 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 35 | 39 |
| Request seconds (including failures) | 960.7 | 1075.4 |
| Requests | 12 | 112 |
| Model weights loaded | 1.93 GB | 0.99 GB |
| Net repair per GB | 17.9 | 57.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 85.0%, vendor 29.4%, amount 92.3%, category 35.7%, note 100.0%

Repair rate per column, yours: date 90.0%, vendor 70.6%, amount 92.3%, category 32.1%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 112 |
| Errors | 0 | 0 |
| Prompt tokens | 17576 | 56431 |
| Completion tokens | 6651 | 13434 |
| Avg gateway latency (ms) | 80045 | 9590 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| drop_junk | qwen2.5:1.5b | 1 | 3 | 5.4 | 0 | 0 |
| amount | qwen2.5:1.5b | 28 | 55 | 192.5 | 0 | 0 |
| date | qwen2.5:1.5b | 28 | 55 | 218.4 | 0 | 0 |
| vendor_whole_harvest_market | qwen2.5:1.5b | 1 | 3 | 12.6 | 0 | 0 |
| vendor_corner_grocer | qwen2.5:1.5b | 1 | 3 | 7.5 | 0 | 0 |
| vendor_fresh_fields | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_daily_pantry | qwen2.5:1.5b | 1 | 4 | 16.3 | 0 | 0 |
| vendor_blue_fork_bistro | qwen2.5:1.5b | 1 | 2 | 8.2 | 0 | 0 |
| vendor_taco_lane | qwen2.5:1.5b | 1 | 3 | 6.8 | 0 | 0 |
| vendor_noodle_house | qwen2.5:1.5b | 1 | 1 | 5.8 | 0 | 0 |
| vendor_sunrise_diner | qwen2.5:1.5b | 1 | 1 | 5.9 | 0 | 0 |
| vendor_metro_transit | qwen2.5:1.5b | 1 | 3 | 11.0 | 0 | 0 |
| vendor_city_cab_co | qwen2.5:1.5b | 1 | 3 | 12.9 | 0 | 0 |
| vendor_rapid_rail | qwen2.5:1.5b | 1 | 1 | 5.6 | 0 | 0 |
| vendor_blue_line_scooters | qwen2.5:1.5b | 1 | 1 | 5.8 | 0 | 0 |
| vendor_northside_power | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_clearwater_utility | qwen2.5:1.5b | 1 | 3 | 11.3 | 0 | 0 |
| vendor_fiber_net | qwen2.5:1.5b | 1 | 1 | 5.8 | 0 | 0 |
| vendor_metro_gas | qwen2.5:1.5b | 1 | 1 | 5.0 | 0 | 0 |
| vendor_maple_court_apartments | qwen2.5:1.5b | 1 | 3 | 13.2 | 0 | 0 |
| vendor_riverside_lofts | qwen2.5:1.5b | 1 | 4 | 9.6 | 0 | 0 |
| vendor_oak_street_property | qwen2.5:1.5b | 1 | 1 | 5.7 | 0 | 0 |
| vendor_starlight_cinema | qwen2.5:1.5b | 1 | 2 | 8.2 | 0 | 0 |
| vendor_vinyl_vault | qwen2.5:1.5b | 1 | 2 | 9.4 | 0 | 0 |
| vendor_game_den | qwen2.5:1.5b | 1 | 2 | 9.0 | 0 | 0 |
| vendor_riverside_theater | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_greenleaf_pharmacy | qwen2.5:1.5b | 1 | 2 | 9.6 | 0 | 0 |
| vendor_summit_dental | qwen2.5:1.5b | 1 | 2 | 8.3 | 0 | 0 |
| vendor_wellness_clinic | qwen2.5:1.5b | 1 | 2 | 8.3 | 0 | 0 |
| vendor_clear_vision_optics | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_paper_trail_supply | qwen2.5:1.5b | 1 | 2 | 8.1 | 0 | 0 |
| vendor_desk_depot | qwen2.5:1.5b | 1 | 1 | 5.1 | 0 | 0 |
| vendor_print_hub | qwen2.5:1.5b | 1 | 1 | 5.9 | 0 | 0 |
| vendor_cable_depot | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| vendor_fix | qwen2.5:1.5b | 1 | 1 | 8.6 | 0 | 0 |
| category_groceries | qwen2.5:1.5b | 1 | 11 | 18.0 | 0 | 0 |
| category_dining | qwen2.5:1.5b | 1 | 7 | 12.4 | 0 | 0 |
| category_transport | qwen2.5:1.5b | 1 | 6 | 23.0 | 0 | 0 |
| category_utilities | qwen2.5:1.5b | 1 | 5 | 16.7 | 0 | 0 |
| category_rent | qwen2.5:1.5b | 1 | 4 | 16.6 | 0 | 0 |
| category_entertainment | qwen2.5:1.5b | 1 | 4 | 8.1 | 0 | 0 |
| category_health | qwen2.5:1.5b | 1 | 5 | 9.3 | 0 | 0 |
| category_office | qwen2.5:1.5b | 1 | 4 | 13.6 | 0 | 0 |
| category_fix | qwen2.5:1.5b | 2 | 9 | 32.3 | 0 | 0 |
| note_blank | qwen2.5:1.5b | 2 | 25 | 82.8 | 0 | 0 |
| note_monthly | qwen2.5:1.5b | 1 | 4 | 15.9 | 0 | 0 |
| note_reimbursable | qwen2.5:1.5b | 1 | 3 | 13.9 | 0 | 0 |
| note_shared_with_roommate | qwen2.5:1.5b | 1 | 4 | 8.9 | 0 | 0 |
| note_receipt_attached | qwen2.5:1.5b | 1 | 3 | 11.1 | 0 | 0 |
| note_paid_by_card | qwen2.5:1.5b | 1 | 7 | 13.3 | 0 | 0 |
| note_auto_pay | qwen2.5:1.5b | 1 | 6 | 19.4 | 0 | 0 |
| note_gift | qwen2.5:1.5b | 1 | 3 | 6.4 | 0 | 0 |
| dedup_groceries | qwen2.5:1.5b | 0 | 0 | 0.0 | 0 | 0 |
| dedup_dining | qwen2.5:1.5b | 1 | 6 | 10.2 | 0 | 0 |
| dedup_transport | qwen2.5:1.5b | 1 | 5 | 16.2 | 0 | 0 |
| dedup_utilities | qwen2.5:1.5b | 1 | 3 | 4.7 | 0 | 0 |
| dedup_rent | qwen2.5:1.5b | 1 | 8 | 12.8 | 1 | 0 |
| dedup_entertainment | qwen2.5:1.5b | 1 | 3 | 4.7 | 0 | 0 |
| dedup_health | qwen2.5:1.5b | 1 | 1 | 3.7 | 0 | 0 |
| dedup_office | qwen2.5:1.5b | 1 | 2 | 3.5 | 0 | 0 |
| dedup_other | qwen2.5:1.5b | 2 | 27 | 52.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| drop_junk | 260 | 37 | 0.4% | 0.5% | ollama: 1 |
| amount | 14452 | 2665 | 24.5% | 17.9% | ollama: 28 |
| date | 19043 | 3148 | 31.8% | 20.3% | ollama: 28 |
| vendor_whole_harvest_market | 344 | 174 | 0.7% | 1.2% | ollama: 1 |
| vendor_corner_grocer | 338 | 51 | 0.6% | 0.7% | ollama: 1 |
| vendor_fresh_fields | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_daily_pantry | 392 | 227 | 0.9% | 1.5% | ollama: 1 |
| vendor_blue_fork_bistro | 292 | 94 | 0.6% | 0.8% | ollama: 1 |
| vendor_taco_lane | 332 | 46 | 0.5% | 0.6% | ollama: 1 |
| vendor_noodle_house | 225 | 59 | 0.4% | 0.5% | ollama: 1 |
| vendor_sunrise_diner | 231 | 60 | 0.4% | 0.6% | ollama: 1 |
| vendor_metro_transit | 330 | 136 | 0.7% | 1.0% | ollama: 1 |
| vendor_city_cab_co | 339 | 177 | 0.7% | 1.2% | ollama: 1 |
| vendor_rapid_rail | 222 | 57 | 0.4% | 0.5% | ollama: 1 |
| vendor_blue_line_scooters | 231 | 60 | 0.4% | 0.5% | ollama: 1 |
| vendor_northside_power | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_clearwater_utility | 345 | 145 | 0.7% | 1.0% | ollama: 1 |
| vendor_fiber_net | 223 | 60 | 0.4% | 0.5% | ollama: 1 |
| vendor_metro_gas | 216 | 46 | 0.4% | 0.5% | ollama: 1 |
| vendor_maple_court_apartments | 359 | 181 | 0.8% | 1.2% | ollama: 1 |
| vendor_riverside_lofts | 422 | 79 | 0.7% | 0.9% | ollama: 1 |
| vendor_oak_street_property | 233 | 54 | 0.4% | 0.5% | ollama: 1 |
| vendor_starlight_cinema | 284 | 93 | 0.5% | 0.8% | ollama: 1 |
| vendor_vinyl_vault | 277 | 117 | 0.6% | 0.9% | ollama: 1 |
| vendor_game_den | 268 | 115 | 0.5% | 0.8% | ollama: 1 |
| vendor_riverside_theater | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_greenleaf_pharmacy | 286 | 121 | 0.6% | 0.9% | ollama: 1 |
| vendor_summit_dental | 283 | 94 | 0.5% | 0.8% | ollama: 1 |
| vendor_wellness_clinic | 285 | 95 | 0.5% | 0.8% | ollama: 1 |
| vendor_clear_vision_optics | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_paper_trail_supply | 282 | 91 | 0.5% | 0.8% | ollama: 1 |
| vendor_desk_depot | 219 | 48 | 0.4% | 0.5% | ollama: 1 |
| vendor_print_hub | 220 | 63 | 0.4% | 0.5% | ollama: 1 |
| vendor_cable_depot | 0 | 0 | 0.0% | 0.0% | n/a |
| vendor_fix | 432 | 47 | 0.7% | 0.8% | ollama: 1 |
| category_groceries | 773 | 132 | 1.3% | 1.7% | ollama: 1 |
| category_dining | 551 | 94 | 0.9% | 1.2% | ollama: 1 |
| category_transport | 493 | 342 | 1.2% | 2.1% | ollama: 1 |
| category_utilities | 439 | 227 | 1.0% | 1.6% | ollama: 1 |
| category_rent | 398 | 244 | 0.9% | 1.5% | ollama: 1 |
| category_entertainment | 384 | 55 | 0.6% | 0.8% | ollama: 1 |
| category_health | 446 | 64 | 0.7% | 0.9% | ollama: 1 |
| category_office | 383 | 181 | 0.8% | 1.3% | ollama: 1 |
| category_fix | 1112 | 432 | 2.2% | 3.0% | ollama: 2 |
| note_blank | 1664 | 1131 | 4.0% | 7.7% | ollama: 2 |
| note_monthly | 378 | 234 | 0.9% | 1.5% | ollama: 1 |
| note_reimbursable | 359 | 194 | 0.8% | 1.3% | ollama: 1 |
| note_shared_with_roommate | 400 | 67 | 0.7% | 0.8% | ollama: 1 |
| note_receipt_attached | 334 | 140 | 0.7% | 1.0% | ollama: 1 |
| note_paid_by_card | 582 | 102 | 1.0% | 1.2% | ollama: 1 |
| note_auto_pay | 501 | 281 | 1.1% | 1.8% | ollama: 1 |
| note_gift | 327 | 40 | 0.5% | 0.6% | ollama: 1 |
| dedup_groceries | 0 | 0 | 0.0% | 0.0% | n/a |
| dedup_dining | 569 | 103 | 1.0% | 0.9% | ollama: 1 |
| dedup_transport | 519 | 253 | 1.1% | 1.5% | ollama: 1 |
| dedup_utilities | 404 | 36 | 0.6% | 0.4% | ollama: 1 |
| dedup_rent | 715 | 103 | 1.2% | 1.2% | ollama: 1 |
| dedup_entertainment | 402 | 36 | 0.6% | 0.4% | ollama: 1 |
| dedup_health | 294 | 48 | 0.5% | 0.3% | ollama: 1 |
| dedup_office | 351 | 24 | 0.5% | 0.3% | ollama: 1 |
| dedup_other | 1988 | 431 | 3.5% | 4.8% | ollama: 2 |

Most request time: **date** (20.3%). Most tokens: **date** (31.8%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c, `qwen2.5:1.5b` 65ec06548149
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 27204
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=experiments/route-1.5b.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `dc3fab52ddc1`, stock `13571dac3037`.
